#!/usr/bin/env bash
# PREP only. Use the isolated ENV-01 cluster, never production.
set -euo pipefail
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
test "$(kubectl get nodes --no-headers | wc -l)" -eq 3
ns=cloudshop-gitops
app=cloudshop-gitops
url=ssh://git@github.com/ben-edu/cloudshop-gitops-lab.git
expected=70d6dfd50ce2437d1be3be759346b0ee83a65740
key="$HOME/.ssh/cloudshop_argocd_lab"
test -s "$key"
test -z "$(kubectl get namespace "$ns" --ignore-not-found -o name)"
test -z "$(kubectl -n argocd get applications.argoproj.io "$app" --ignore-not-found -o name)"
test -z "$(kubectl -n argocd get appprojects.argoproj.io "$app" --ignore-not-found -o name)"
test -z "$(kubectl -n argocd get secret cloudshop-gitops-repo --ignore-not-found -o name)"
kubectl -n argocd rollout status deployment/argocd-repo-server --timeout=30s

repo="$HOME/ambient-it-kubernetes-training"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/bootstrap.yaml" "$tmp/known_hosts"; rmdir "$tmp"' EXIT
git -C "$repo" show a6d4c65efaa09d312390e7b66eed8e642bccd8cd:labs/day-02/gitops/bootstrap/argocd-cloudshop.yaml > "$tmp/bootstrap.yaml"
test "$(git hash-object "$tmp/bootstrap.yaml")" = "78b09268e8d62f53f010e779044df7ec829ce2a0"
kubectl -n argocd get configmap argocd-ssh-known-hosts-cm -o jsonpath='{.data.ssh_known_hosts}' > "$tmp/known_hosts"
ssh-keygen -F github.com -f "$tmp/known_hosts" >/dev/null

kubectl create namespace "$ns"
kubectl -n argocd create secret generic cloudshop-gitops-repo \
  --from-literal=type=git \
  --from-literal=url="$url" \
  --from-literal=project="$app" \
  --from-file=sshPrivateKey="$key"
kubectl -n argocd label secret cloudshop-gitops-repo argocd.argoproj.io/secret-type=repository

time (
  kubectl apply -f "$tmp/bootstrap.yaml"
  state=""
  for i in $(seq 1 60); do
    state=$(kubectl -n argocd get applications.argoproj.io "$app" \
      -o jsonpath='{.status.sync.revision}{" "}{.status.sync.status}{" "}{.status.health.status}')
    echo "ARGO_STATE=$state"
    if [ "$state" = "$expected Synced Healthy" ]; then break; fi
    sleep 5
  done
  test "$state" = "$expected Synced Healthy"
  kubectl -n "$ns" rollout status deployment/commandes --timeout=60s
)
test "$(kubectl -n "$ns" get deployment commandes -o jsonpath='{.spec.replicas}')" = 1
test "$(kubectl -n "$ns" get deployment commandes -o jsonpath='{.status.readyReplicas}')" = 1
kubectl -n "$ns" get deployment,pods,svc -o wide
kubectl -n argocd get applications.argoproj.io "$app"
kubectl -n cloudshop get pods
kubectl -n cloudshop-db get pods
kubectl top pods -n argocd || true
kubectl top pods -n "$ns" || true
free -h
df -h /
echo GITOPS_INITIAL_PASS
