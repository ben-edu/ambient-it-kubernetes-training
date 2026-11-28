#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../configuration/guard-start.sh
python3 probe.py verify
bash ../../day-01/deploy/check-order.sh
