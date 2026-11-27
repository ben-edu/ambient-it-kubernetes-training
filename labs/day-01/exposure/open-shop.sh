#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source guard.sh
[[ "$(kubectl -n cloudshop get svc catalogue -o jsonpath='{.spec.type}/{.spec.selector.app}/{.spec.ports[0].port}/{.spec.ports[0].targetPort}')" == ClusterIP/catalogue/8080/8080 ]] || stop "Service catalogue inattendu"
kubectl -n cloudshop rollout status deploy/catalogue --timeout=90s
[[ -z "$(ss -lntH 'sport = :18083')" ]] || stop "Port 18083 occupé"
# Foreground, IPv4 loopback only. Ctrl+C ends the tunnel, not the workloads.
exec kubectl -n cloudshop port-forward --address 127.0.0.1 svc/catalogue 18083:8080
