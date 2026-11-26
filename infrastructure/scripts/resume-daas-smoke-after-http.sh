#!/usr/bin/env bash
# ENV03-04a continuation ONLY after initial smoke stopped at CloudShop HTTP.
# Preserve existing cluster; no re-import/recreation. Do not execute on ENV-01.
set -euo pipefail
export LC_ALL=C
umask 077
. /etc/os-release
test "$ID" = ubuntu
test "$VERSION_ID" = 24.04
test "$(dpkg --print-architecture)" = amd64
test "$(systemd-detect-virt)" = kvm
test "$(nproc)" -ge 6
test "$(id -u)" -ne 0
test -z "${DOCKER_HOST:-}"
test "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" = unix:///var/run/docker.sock
test "$(docker version --format '{{.Server.Version}}')" = 29.10.0
root="$HOME/cloudshop-lab"
export KUBECONFIG="$HOME/.cloudshop-daas-smoke-kubeconfig"
test -f "$KUBECONFIG"
test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = https://127.0.0.1:16443
test "$(k3d cluster list --no-headers | awk '{print $1}')" = cloudshop-k8s
test "$(kubectl get nodes --no-headers | wc -l)" -eq 3
kubectl wait --for=condition=Ready nodes --all --timeout=90s
for ns in cloudshop-db argocd cloudshop-gitops cloudshop-logging cloudshop-metrics cert-manager opentelemetry-operator-system cloudshop-tracing; do
  test -z "$(kubectl get ns "$ns" --ignore-not-found -o name)" || { echo "STOP: namespace already exists $ns"; exit 1; }
done
cd "$root/cache"
sha256sum -c manifests.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
echo '=== CLOUDSHOP NETWORK CHECK ==='
kubectl -n cloudshop get pods,svc,endpointslices -o wide
for d in catalogue commandes; do
  kubectl -n cloudshop rollout status deployment/"$d" --timeout=90s
done
if ! kubectl -n cloudshop exec -i deployment/catalogue -- python - <<'PY'
import json,socket,time,urllib.request
from urllib.error import URLError,HTTPError
base="http://catalogue.cloudshop.svc.cluster.local:8080"
orders="http://commandes.cloudshop.svc.cluster.local:8080"
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def request(url, data=None):
    req=urllib.request.Request(url,data=data,headers={"Content-Type":"application/json"} if data else {})
    with opener.open(req,timeout=5) as r:
        assert r.status==200
        return json.load(r)
for i in range(1,13):
    try:
        request("http://127.0.0.1:8080/health")
        request(orders+"/health")
        assert len(request(base+"/api/products"))==3
        obj=request(base+"/api/orders",b'{"product_id":"P01","quantity":2}')
        assert obj["total_cents"]==5000 and obj["order_version"]=="1.0",obj
    except (URLError, OSError, TimeoutError) as exc:
        print("HTTP attempt",i,"failed:",str(exc),flush=True)
        if i==12: raise
        time.sleep(3)
    else:
        print("DAAS_CLOUDSHOP_HTTP_PASS",json.dumps(obj),flush=True)
        break
PY
then
  echo '=== NETWORK DIAGNOSTICS (READ ONLY) ==='
  kubectl -n cloudshop get pods,svc,endpointslices -o wide
  kubectl -n cloudshop logs deployment/catalogue --tail=15 || true
  kubectl -n cloudshop logs deployment/commandes --tail=15 || true
  kubectl -n cloudshop exec -i deployment/catalogue -- python - <<'PY' || true
import socket,urllib.request
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
for host in ("127.0.0.1","catalogue.cloudshop.svc.cluster.local","commandes.cloudshop.svc.cluster.local"):
    try:
        print(host,"DNS",socket.getaddrinfo(host,8080,type=socket.SOCK_STREAM)[0][4][0],flush=True)
        with opener.open("http://"+host+":8080/health",timeout=5) as r:
            print(host,"HTTP",r.status,flush=True)
    except Exception as e:
        print(host,type(e).__name__,str(e),flush=True)
PY
  echo DAAS_CLOUDSHOP_HTTP_FAIL
  exit 1
fi
echo '=== POSTGRESQL PRIMARY/STANDBY ==='
kubectl create namespace cloudshop-db
printf '%s' "$(openssl rand -hex 24)" > "$tmp/db-admin"
printf '%s' "$(openssl rand -hex 24)" > "$tmp/db-repl"
kubectl -n cloudshop-db create secret generic pg-lab-auth --from-file=admin-password="$tmp/db-admin" --from-file=replication-password="$tmp/db-repl"
rm -f "$tmp/db-admin" "$tmp/db-repl"
cidr=$(kubectl get node k3d-cloudshop-k8s-agent-1 -o jsonpath='{.spec.podCIDR}')
python3 - "$root" "$cidr" "$tmp/primary.yaml" <<'PY'
import ipaddress,sys,yaml
from pathlib import Path
root,cidr,out=sys.argv[1:]
assert ipaddress.ip_network(cidr).version==4
src=Path(root)/"labs/day-03/kubernetes/postgres-primary.yaml"
docs=list(yaml.safe_load_all(src.read_text()))
for doc in docs:
    if doc["kind"]=="StatefulSet":
        for env in doc["spec"]["template"]["spec"]["containers"][0]["env"]:
            if env["name"]=="STANDBY_CIDR": env["value"]=cidr
Path(out).write_text(yaml.safe_dump_all(docs,sort_keys=False))
print("STANDBY_CIDR",cidr)
PY
kubectl apply -f "$tmp/primary.yaml"
kubectl -n cloudshop-db rollout status statefulset/pg-primary --timeout=300s
kubectl apply -f "$root/labs/day-03/kubernetes/postgres-standby.yaml"
kubectl -n cloudshop-db rollout status statefulset/pg-standby --timeout=300s
ready=0
for i in $(seq 1 30); do
  state=$(kubectl -n cloudshop-db exec pg-primary-0 -- psql -X -U postgres -d cloudshop -Atc "SELECT application_name||'|'||state||'|'||sync_state FROM pg_stat_replication")
  if grep -Fxq 'cloudshop-standby|streaming|async' <<< "$state"; then ready=1; break; fi
  sleep 2
done
test "$ready" = 1
test "$(kubectl -n cloudshop-db exec pg-standby-0 -- psql -X -U postgres -d cloudshop -Atc 'SELECT pg_is_in_recovery()')" = t
echo "DAAS_POSTGRES_STREAMING_PASS $state"
echo '=== ARGO CD / PUBLIC GITOPS HTTPS (PINNED REVISION) ==='
kubectl create namespace argocd
kubectl apply --server-side -n argocd -f "$root/cache/argocd-v3.6.3.yaml"
kubectl -n argocd rollout status statefulset/argocd-application-controller --timeout=300s
for d in $(kubectl -n argocd get deployments -o name); do
  kubectl -n argocd rollout status "$d" --timeout=300s
done
kubectl create namespace cloudshop-gitops
cat <<'YAML' | kubectl apply -f -
apiVersion: argoproj.io/v1alpha1
kind: AppProject
metadata:
  name: cloudshop-gitops
  namespace: argocd
spec:
  sourceRepos:
    - https://github.com/ben-edu/cloudshop-gitops-lab.git
  destinations:
    - server: https://kubernetes.default.svc
      namespace: cloudshop-gitops
  clusterResourceWhitelist: []
  namespaceResourceWhitelist:
    - group: apps
      kind: Deployment
    - group: ""
      kind: Service
---
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: cloudshop-gitops
  namespace: argocd
spec:
  project: cloudshop-gitops
  source:
    repoURL: https://github.com/ben-edu/cloudshop-gitops-lab.git
    targetRevision: fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241
    path: workloads
  destination:
    server: https://kubernetes.default.svc
    namespace: cloudshop-gitops
  syncPolicy:
    automated:
      prune: false
      selfHeal: true
YAML
ready=0
for i in $(seq 1 90); do
  state=$(kubectl -n argocd get application cloudshop-gitops -o jsonpath='{.status.sync.revision} {.status.sync.status} {.status.health.status}')
  if [ "$state" = "fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241 Synced Healthy" ]; then ready=1; break; fi
  sleep 3
done
test "$ready" = 1
kubectl -n cloudshop-gitops rollout status deployment/commandes --timeout=180s
test "$(kubectl -n cloudshop-gitops get deployment commandes -o jsonpath='{.status.readyReplicas}')" = 2
echo "DAAS_GITOPS_HTTPS_PASS $state"
echo '=== FLUENTD / PROMETHEUS / GRAFANA ==='
kubectl create namespace cloudshop-logging
kubectl apply -f "$root/labs/day-03/observability/fluentd.yaml"
kubectl -n cloudshop-logging rollout status deployment/fluentd-receiver --timeout=300s
kubectl -n cloudshop-logging rollout status daemonset/fluentd-collector --timeout=300s
test "$(kubectl -n cloudshop-logging get daemonset fluentd-collector -o jsonpath='{.status.numberReady}')" = 3
kubectl create namespace cloudshop-metrics
printf '%s' "$(openssl rand -hex 24)" > "$tmp/grafana-password"
kubectl -n cloudshop-metrics create secret generic grafana-lab-auth --from-file=password="$tmp/grafana-password"
rm -f "$tmp/grafana-password"
kubectl apply -f "$root/labs/day-03/observability/metrics.yaml"
for d in prometheus grafana; do kubectl -n cloudshop-metrics rollout status deployment/"$d" --timeout=300s; done
kubectl -n cloudshop exec -i deployment/catalogue -- python - <<'PY'
import json,time,urllib.request
url="http://prometheus.cloudshop-metrics.svc.cluster.local:9090/api/v1/query?query=up"
for i in range(30):
    try:
        with urllib.request.urlopen(url,timeout=5) as r: data=json.load(r)
        up={x["metric"]["job"]:x["value"][1] for x in data["data"]["result"]}
        if all(up.get(j)=="1" for j in ("prometheus","kubernetes-api","argocd")): break
    except Exception: pass
    time.sleep(3)
else: raise SystemExit("Prometheus targets not all UP")
with urllib.request.urlopen("http://grafana.cloudshop-metrics.svc.cluster.local:3000/api/health",timeout=5) as r:
    assert r.status==200 and json.load(r)["database"]=="ok"
print("DAAS_METRICS_HEALTH_PASS",up)
PY
echo '=== CERT-MANAGER / OPENTELEMETRY OPERATOR ==='
kubectl apply --server-side -f "$root/cache/cert-manager-v1.21.3.yaml"
for d in cert-manager cert-manager-cainjector cert-manager-webhook; do kubectl -n cert-manager rollout status deployment/"$d" --timeout=300s; done
ready=0
for i in $(seq 1 30); do
  if printf '%s\n' 'apiVersion: cert-manager.io/v1' 'kind: Issuer' 'metadata:' '  name: smoke-probe' '  namespace: cert-manager' 'spec:' '  selfSigned: {}' | kubectl create --dry-run=server -f - > "$tmp/webhook.log" 2>&1; then ready=1; break; fi
  sleep 3
done
if [ "$ready" != 1 ]; then cat "$tmp/webhook.log"; exit 1; fi
kubectl apply --server-side -f "$root/cache/opentelemetry-operator-v0.162.0.yaml"
kubectl -n opentelemetry-operator-system rollout status deployment/opentelemetry-operator-controller-manager --timeout=300s
kubectl -n opentelemetry-operator-system wait --for=condition=Ready certificate --all --timeout=180s
kubectl wait --for=condition=Established crd/opentelemetrycollectors.opentelemetry.io --timeout=60s
kubectl create namespace cloudshop-tracing
collector="$root/labs/day-03/observability/otel-collector.yaml"
ready=0
for i in $(seq 1 30); do
  if kubectl apply --dry-run=server -f "$collector" > "$tmp/webhook.log" 2>&1; then ready=1; break; fi
  sleep 3
done
if [ "$ready" != 1 ]; then cat "$tmp/webhook.log"; exit 1; fi
kubectl apply -f "$collector"
ready=0
for i in $(seq 1 30); do
  if kubectl -n cloudshop-tracing get deployment cloudshop-traces-collector >/dev/null 2>&1; then ready=1; break; fi
  sleep 3
done
test "$ready" = 1
kubectl -n cloudshop-tracing rollout status deployment/cloudshop-traces-collector --timeout=300s
test "$(kubectl -n cloudshop-tracing get deployment cloudshop-traces-collector -o jsonpath='{.metadata.ownerReferences[0].kind} {.metadata.ownerReferences[0].name}')" = "OpenTelemetryCollector cloudshop-traces"
echo DAAS_OTEL_OPERATOR_READY_PASS
kubectl get nodes
kubectl get pods -A -o wide
kubectl get pvc -A
kubectl top nodes || true
free -h
df -h /
echo DAAS_SMOKE_PASS
echo 'Cluster retained for targeted reset; do not clone yet.'
