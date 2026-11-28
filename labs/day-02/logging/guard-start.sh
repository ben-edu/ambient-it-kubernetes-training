#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../configuration/guard-start.sh
ns=$(kubectl get ns cloudshop-logging --ignore-not-found -o name)
test -z "$ns"
objects=$(kubectl get job/lab-calcul rs/lab-workers ds/lab-agents -n cloudshop --ignore-not-found -o name)
test -z "$objects"
objects=$(kubectl get pods,deployments,rs,ds,jobs,svc -n cloudshop -l training.cloudshop/controller -o name)
test -z "$objects"
listeners=$(ss -lntH 'sport = :18083')
test -z "$listeners"
for n in server-0 agent-0 agent-1; do
  docker exec "k3d-cloudshop-k8s-$n" ctr -n k8s.io images ls | grep -F 'docker.io/library/fluentd:v1.19.4-debian-1.0' | grep -F linux/amd64
done
python3 probe.py preflight
