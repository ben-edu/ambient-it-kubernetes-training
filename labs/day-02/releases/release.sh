#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
[[ "$#" == 2 ]]
if [[ "$1" == start ]]; then
  bash ../rolling-update/check.sh start
fi
python3 release.py "$@"
if [[ "$1" == cleanup ]]; then
  bash ../configuration/guard-start.sh
  bash ../rolling-update/check.sh state 1.0
fi
