#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
kubectl -n cloudshop exec -i deploy/catalogue -c catalogue -- python -u - < traffic.py
