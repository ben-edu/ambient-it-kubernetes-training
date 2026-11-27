#!/usr/bin/env bash
# CLASS — run only in the dedicated lab terminal; no application deployment.
set -euo pipefail
[[ "${KUBECONFIG:-}" == "$HOME/.cloudshop-kubeconfig" ]]
[[ "$(kubectl config current-context)" == k3d-cloudshop-k8s ]]
[[ "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" == https://127.0.0.1:16443 ]]
cd "$(dirname "$0")"
kubectl -n cloudshop exec -i deployment/catalogue -- python - < probe.py
