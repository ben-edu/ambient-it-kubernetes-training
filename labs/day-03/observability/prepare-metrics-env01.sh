#!/usr/bin/env bash
# PREP: ENV-01 only. No external exposure, no automatic cluster cleanup.
set -euo pipefail
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
test "$(kubectl get nodes --no-headers | wc -l)" -eq 3
ns=cloudshop-metrics
test -z "$(kubectl get ns "$ns" --ignore-not-found -o name)"
test -z "$(kubectl get clusterrole cloudshop-prometheus-metrics --ignore-not-found -o name)"
test -z "$(kubectl get clusterrolebinding cloudshop-prometheus-metrics --ignore-not-found -o name)"
awk '/^MemAvailable:/ {exit !($2 >= 3*1024*1024)}' /proc/meminfo
command -v python3 >/dev/null
command -v openssl >/dev/null
test -z "$(ss -lntH '( sport = :19090 or sport = :13000 )')"
repo="$HOME/ambient-it-kubernetes-training"
umask 077
tmp=$(mktemp -d)
p1="" p2=""
cleanup() {
  if [ -n "$p1" ]; then kill "$p1" 2>/dev/null || true; wait "$p1" 2>/dev/null || true; fi
  if [ -n "$p2" ]; then kill "$p2" 2>/dev/null || true; wait "$p2" 2>/dev/null || true; fi
  rm -f "$tmp/metrics.yaml" "$tmp/password" "$tmp/prom.log" "$tmp/grafana.log"
  rmdir "$tmp"
}
trap cleanup EXIT
git -C "$repo" show 7843c0732827972b45aab095252c133527979f6e:labs/day-03/observability/metrics.yaml > "$tmp/metrics.yaml"
test "$(git hash-object "$tmp/metrics.yaml")" = "b54f6a65998f60476fb3a6d833c39178422553cc"
free -h
df -h /
openssl rand -hex 24 | tr -d '\n' > "$tmp/password"
kubectl create ns "$ns"
kubectl -n "$ns" create secret generic grafana-lab-auth --from-file=password="$tmp/password"
time (
  kubectl apply -f "$tmp/metrics.yaml"
  kubectl -n "$ns" rollout status deployment/prometheus --timeout=300s
  kubectl -n "$ns" rollout status deployment/grafana --timeout=300s
)
kubectl -n "$ns" get pods,svc -o wide
kubectl -n "$ns" get pods -o jsonpath='{range .items[*]}{.metadata.name}{" "}{.status.containerStatuses[0].imageID}{"\n"}{end}'
kubectl -n "$ns" port-forward --address 127.0.0.1 svc/prometheus 19090:9090 > "$tmp/prom.log" 2>&1 &
p1=$!
kubectl -n "$ns" port-forward --address 127.0.0.1 svc/grafana 13000:3000 > "$tmp/grafana.log" 2>&1 &
p2=$!
python3 - "$tmp/password" <<'PY'
import base64, json, sys, time, urllib.parse, urllib.request
from pathlib import Path
auth = "Basic " + base64.b64encode(b"admin:" + Path(sys.argv[1]).read_bytes()).decode()
prom = "http://127.0.0.1:19090"
graf = "http://127.0.0.1:13000"
def get(base, path, headers=None):
    req = urllib.request.Request(base + path, headers=headers or {})
    with urllib.request.urlopen(req, timeout=8) as response:
        return json.load(response)
def query(base, prefix, expr, headers=None):
    obj = get(base, prefix + "?" + urllib.parse.urlencode({"query":expr}), headers)
    assert obj["status"] == "success", "query status"
    return obj["data"]["result"]
last = ""
for _ in range(30):
    try:
        targets = query(prom, "/api/v1/query", "up")
        states = {x["metric"]["job"]: x["value"][1] for x in targets}
        assert states == {"prometheus":"1","kubernetes-api":"1","argocd":"1"}, states
        api = query(prom, "/api/v1/query", "sum(apiserver_request_total)")
        assert api and float(api[0]["value"][1]) > 0, "API samples missing"
        argo = query(prom, "/api/v1/query", 'argocd_app_info{name="cloudshop-gitops"}')
        assert argo, "Argo app sample missing"
        dash = get(graf, "/api/dashboards/uid/cloudshop-overview", {"Authorization":auth})
        assert dash["dashboard"]["uid"] == "cloudshop-overview"
        via = query(graf, "/api/datasources/proxy/uid/cloudshop-prometheus/api/v1/query", "up", {"Authorization":auth})
        assert {x["metric"]["job"]:x["value"][1] for x in via} == states
        print("PROMETHEUS_TARGETS", json.dumps(states))
        print("API_REQUESTS_TOTAL", api[0]["value"][1])
        print("ARGO_APP_METRIC", json.dumps(argo[0]["metric"]))
        print("GRAFANA_DASHBOARD", dash["dashboard"]["title"], "PANELS", len(dash["dashboard"]["panels"]))
        print("GRAFANA_DATASOURCE_QUERY_PASS")
        break
    except Exception as exc:
        last = str(exc)
        time.sleep(5)
else:
    raise SystemExit("Metrics verification failed: "+last)
PY
kubectl top pods -n "$ns" || true
kubectl -n cloudshop get pods
kubectl -n cloudshop-db get pods
kubectl -n cloudshop-logging get pods
kubectl -n argocd get applications.argoproj.io
free -h
df -h /
vmstat 1 3
echo PROMETHEUS_GRAFANA_API_PASS
