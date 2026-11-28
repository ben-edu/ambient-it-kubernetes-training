#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
if [[ "$#" != 1 ]]; then exit 2; fi
if [[ "$1" == start ]]; then bash ../configuration/guard-start.sh; fi
python3 check.py "$1"
if [[ "$1" == cleanup ]]; then
  bash ../configuration/guard-start.sh
  bash ../../day-01/deploy/check-order.sh
fi
