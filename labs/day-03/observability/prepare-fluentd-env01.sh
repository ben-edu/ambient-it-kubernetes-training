#!/usr/bin/env bash
# PREP: isolated ENV-01 only. No production, no automatic cleanup.
set -euo pipefail
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
test "$(kubectl get nodes --no-headers | wc -l)" -eq 3
test -z "$(kubectl get ns cloudshop-logging --ignore-not-found -o name)"
awk '/^MemAvailable:/ {exit !($2 >= 3*1024*1024)}' /proc/meminfo
ns=cloudshop-logging
srcns=cloudshop-gitops
image=docker.io/library/fluentd:v1.19.4-debian-1.0
repo="$HOME/ambient-it-kubernetes-training"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
git -C "$repo" show 10443cc288826818222a58d9faa401ad265bd42e:labs/day-03/observability/fluentd.yaml > "$tmp"
test "$(git hash-object "$tmp")" = "cf7cdf085adebfedfba107a40df71f9279d9dd99"

# Verify real CRI log files on both nodes before deployment.
for n in agent-0 agent-1; do
  docker exec "k3d-cloudshop-k8s-$n" sh -ec 'ls /var/log/pods/cloudshop-gitops_commandes-*/commandes/*.log'
done
free -h
df -h /
time docker pull --platform linux/amd64 "$image"
docker image inspect "$image" --format 'ID={{.Id}} Architecture={{.Architecture}} RepoDigests={{json .RepoDigests}}'
for n in server-0 agent-0 agent-1; do
  echo "=== IMPORT $n ==="
  time docker image save --platform=linux/amd64 "$image" | docker exec -i "k3d-cloudshop-k8s-$n" ctr -n k8s.io images import --platform linux/amd64 -
  docker exec "k3d-cloudshop-k8s-$n" ctr -n k8s.io images ls | grep -F "$image" | grep -F linux/amd64
done
kubectl create ns "$ns"
time (
  kubectl apply -f "$tmp"
  kubectl -n "$ns" rollout status deployment/fluentd-receiver --timeout=180s
  kubectl -n "$ns" rollout status daemonset/fluentd-collector --timeout=180s
)
test "$(kubectl -n "$ns" get ds fluentd-collector -o jsonpath='{.status.desiredNumberScheduled} {.status.numberReady}')" = "3 3"
kubectl -n "$ns" get pods,svc -o wide
kubectl -n "$srcns" get pods -l app=commandes -o wide
pods=$(kubectl -n "$srcns" get pods -l app=commandes -o jsonpath='{range .items[*]}{.metadata.name}{"\n"}{end}')
mapfile -t targets <<< "$pods"
test "${#targets[@]}" -eq 2
test "$(kubectl -n "$srcns" get pods -l app=commandes -o jsonpath='{range .items[*]}{.spec.nodeName}{"\n"}{end}' | sort -u | wc -l)" -eq 2
# Allow tail discovery before sending unique requests.
sleep 10
marker="logging-probe-$(date +%s)-$(openssl rand -hex 4)"
for pod in "${targets[@]}"; do
  echo "=== REQUEST $pod ==="
  kubectl -n "$srcns" exec "$pod" -- python -c '
import sys, urllib.request, urllib.error
try:
    urllib.request.urlopen("http://127.0.0.1:8080/"+sys.argv[1], timeout=5)
except urllib.error.HTTPError as e:
    print("HTTP",e.code)
    assert e.code == 404
else:
    raise SystemExit("Expected HTTP 404")
' "$marker-$pod"
done
for pod in "${targets[@]}"; do
  found=""
  for i in $(seq 1 30); do
    found=$(kubectl -n "$ns" logs deployment/fluentd-receiver --since=5m | grep -F "$marker-$pod" || true)
    if [ -n "$found" ]; then break; fi
    sleep 2
  done
  test -n "$found"
  printf '%s\n' "$found"
done
kubectl top pods -n "$ns" || true
kubectl -n cloudshop get pods
kubectl -n cloudshop-db get pods
free -h
df -h /
echo FLUENTD_DISTRIBUTED_LOGS_PASS
