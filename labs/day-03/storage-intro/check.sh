#!/usr/bin/env bash
# Read-only start of J3; reuse verified J2 session, never reconstruct baseline.
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 1 ]]
bash ../../day-02/day-end/check.sh "$1"
kubectl get storageclass
kubectl get pvc -A
kubectl get pv
kubectl get deployment/local-path-provisioner -n kube-system
free -h
df -h /
python3 check.py
