#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
if [[ "$#" == 1 && "$1" == start ]]; then
  bash ../configuration/guard-start.sh
  listeners=$(ss -lntH 'sport = :18083')
  test -z "$listeners"
  objects=$(kubectl get job/lab-calcul rs/lab-workers ds/lab-agents -n cloudshop --ignore-not-found -o name)
  test -z "$objects"
  objects=$(kubectl get pods,deployments,rs,ds,jobs,svc -n cloudshop -l training.cloudshop/controller -o name)
  test -z "$objects"
  for n in server-0 agent-0 agent-1; do
    for version in 1.0 1.1; do
      docker exec "k3d-cloudshop-k8s-$n" ctr -n k8s.io images ls | awk -v ref="docker.io/library/cloudshop-commandes:$version" '$1 == ref' | grep -F linux/amd64
    done
  done
  python3 check.py state 1.0
else
  python3 check.py "$@"
fi
