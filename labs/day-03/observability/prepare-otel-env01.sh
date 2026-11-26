#!/usr/bin/env bash
# PREP: isolated ENV-01 only; installs cluster-scoped CRDs/RBAC/webhooks.
set -euo pipefail
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
test "$(kubectl get nodes --no-headers | wc -l)" -eq 3
for ns in cert-manager opentelemetry-operator-system cloudshop-tracing; do
  test -z "$(kubectl get namespace "$ns" --ignore-not-found -o name)"
done
test -z "$(kubectl get crd -o name | grep -E '\.(cert-manager\.io|acme\.cert-manager\.io|opentelemetry\.io)$' || true)"
awk '/^MemAvailable:/ {exit !($2 >= 3*1024*1024)}' /proc/meminfo
repo="$HOME/ambient-it-kubernetes-training"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/cert-manager.yaml" "$tmp/operator.yaml" "$tmp/collector.yaml" "$tmp/probe.out" "$tmp/webhook.log" "$tmp/trace.log"; rmdir "$tmp"' EXIT
git -C "$repo" show 0ab35be28de1bc8c1a14bf0d02d2cadeb6d237c1:labs/day-03/observability/otel-collector.yaml > "$tmp/collector.yaml"
test "$(git hash-object "$tmp/collector.yaml")" = "892cc8de5b6ede80a0fbabb446505485eccbaae8"
curl --fail --silent --show-error --location --max-time 120 https://github.com/cert-manager/cert-manager/releases/download/v1.21.3/cert-manager.yaml -o "$tmp/cert-manager.yaml"
curl --fail --silent --show-error --location --max-time 120 https://github.com/open-telemetry/opentelemetry-operator/releases/download/v0.162.0/opentelemetry-operator.yaml -o "$tmp/operator.yaml"
test -s "$tmp/cert-manager.yaml" && test -s "$tmp/operator.yaml"
sha256sum "$tmp/cert-manager.yaml" "$tmp/operator.yaml"
free -h
df -h /
time (
  kubectl apply --server-side -f "$tmp/cert-manager.yaml"
  kubectl -n cert-manager rollout status deployment/cert-manager --timeout=300s
  kubectl -n cert-manager rollout status deployment/cert-manager-cainjector --timeout=300s
  kubectl -n cert-manager rollout status deployment/cert-manager-webhook --timeout=300s
  ready=0
  for i in $(seq 1 30); do
    if printf '%s\n' 'apiVersion: cert-manager.io/v1' 'kind: Issuer' 'metadata:' '  name: cloudshop-webhook-probe' '  namespace: cert-manager' 'spec:' '  selfSigned: {}' | kubectl create --dry-run=server -f - > "$tmp/webhook.log" 2>&1; then
      ready=1; break
    fi
    sleep 3
  done
  if [ "$ready" -ne 1 ]; then cat "$tmp/webhook.log"; exit 1; fi
  kubectl apply --server-side -f "$tmp/operator.yaml"
  kubectl -n opentelemetry-operator-system rollout status deployment/opentelemetry-operator-controller-manager --timeout=300s
  kubectl -n opentelemetry-operator-system wait --for=condition=Ready certificate --all --timeout=180s
  kubectl wait --for=condition=Established crd/opentelemetrycollectors.opentelemetry.io --timeout=60s
  kubectl create ns cloudshop-tracing
  ready=0
  for i in $(seq 1 30); do
    if kubectl apply --dry-run=server -f "$tmp/collector.yaml" > "$tmp/webhook.log" 2>&1; then
      ready=1; break
    fi
    sleep 3
  done
  if [ "$ready" -ne 1 ]; then cat "$tmp/webhook.log"; exit 1; fi
  kubectl apply -f "$tmp/collector.yaml"
  ready=0
  for i in $(seq 1 30); do
    if kubectl -n cloudshop-tracing get deployment cloudshop-traces-collector >/dev/null 2>&1; then ready=1; break; fi
    sleep 3
  done
  test "$ready" = 1
  kubectl -n cloudshop-tracing rollout status deployment/cloudshop-traces-collector --timeout=300s
)
kubectl -n cert-manager get pods
kubectl -n opentelemetry-operator-system get pods,certificate
kubectl -n cloudshop-tracing get opentelemetrycollector,deployment,pods,svc -o wide
kubectl -n cloudshop-tracing get deployment cloudshop-traces-collector -o jsonpath='{.metadata.ownerReferences[0].kind}{" "}{.metadata.ownerReferences[0].name}{"\n"}'
test "$(kubectl -n cloudshop-tracing get deployment cloudshop-traces-collector -o jsonpath='{.metadata.ownerReferences[0].kind} {.metadata.ownerReferences[0].name}')" = "OpenTelemetryCollector cloudshop-traces"
# Synthetic client-side trace measures a real HTTP request, no modification to application.
pod=$(kubectl -n cloudshop-gitops get pods -l app=commandes -o jsonpath='{.items[0].metadata.name}')
kubectl -n cloudshop-gitops exec -i "$pod" -- python - <<'PY' | tee "$tmp/probe.out"
import json, secrets, time, urllib.request
trace = secrets.token_hex(16)
parent, child = secrets.token_hex(8), secrets.token_hex(8)
start = time.time_ns()
with urllib.request.urlopen("http://commandes.cloudshop-gitops.svc.cluster.local:8080/health", timeout=8) as r:
    assert r.status == 200
    r.read()
end = time.time_ns()
spans = [
    {"traceId":trace,"spanId":parent,"name":"cloudshop-lab-transaction","kind":1,"startTimeUnixNano":str(start),"endTimeUnixNano":str(time.time_ns()),"status":{"code":1}},
    {"traceId":trace,"spanId":child,"parentSpanId":parent,"name":"cloudshop-lab-http-health","kind":3,"startTimeUnixNano":str(start),"endTimeUnixNano":str(end),"attributes":[{"key":"http.response.status_code","value":{"intValue":"200"}}],"status":{"code":1}},
]
payload={"resourceSpans":[{"resource":{"attributes":[{"key":"service.name","value":{"stringValue":"cloudshop-lab-probe"}}]},"scopeSpans":[{"scope":{"name":"cloudshop-manual-probe"},"spans":spans}]}]}
req=urllib.request.Request("http://cloudshop-traces-collector.cloudshop-tracing.svc.cluster.local:4318/v1/traces",data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"},method="POST")
with urllib.request.urlopen(req,timeout=10) as r:
    assert r.status == 200
    body=json.loads(r.read())
    assert int(body.get("partialSuccess",{}).get("rejectedSpans",0)) == 0
print("TRACE_ID="+trace)
print("PARENT_SPAN_ID="+parent)
print("CHILD_SPAN_ID="+child)
print("HTTP_HEALTH=200 OTLP_ACCEPTED=2")
PY
trace=$(sed -n 's/^TRACE_ID=//p' "$tmp/probe.out")
parent=$(sed -n 's/^PARENT_SPAN_ID=//p' "$tmp/probe.out")
child=$(sed -n 's/^CHILD_SPAN_ID=//p' "$tmp/probe.out")
test "${#trace}" = 32 && test "${#parent}" = 16 && test "${#child}" = 16
ready=0
for i in $(seq 1 30); do
  kubectl -n cloudshop-tracing logs deployment/cloudshop-traces-collector --since=5m > "$tmp/trace.log" 2>&1
  if [ "$(grep -ic "Trace ID.*$trace" "$tmp/trace.log" || true)" -ge 2 ] &&
     grep -iE "Parent ID.*$parent" "$tmp/trace.log" >/dev/null &&
     grep -iE "ID.*$child" "$tmp/trace.log" >/dev/null &&
     grep -F 'cloudshop-lab-transaction' "$tmp/trace.log" >/dev/null &&
     grep -F 'cloudshop-lab-http-health' "$tmp/trace.log" >/dev/null; then ready=1; break; fi
  sleep 2
done
grep -E -i "$trace|$parent|$child|cloudshop-lab-" "$tmp/trace.log" || true
test "$ready" = 1
kubectl top pods -n cert-manager || true
kubectl top pods -n opentelemetry-operator-system || true
kubectl top pods -n cloudshop-tracing || true
kubectl top pods -n cloudshop-metrics || true
kubectl -n cloudshop get pods
kubectl -n cloudshop-db get pods
kubectl -n cloudshop-logging get pods
kubectl -n argocd get applications.argoproj.io
free -h
df -h /
vmstat 1 3
echo OTEL_OPERATOR_CORRELATED_SPANS_PASS
