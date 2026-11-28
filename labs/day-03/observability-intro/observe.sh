#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 2 ]]
bash ../../day-01/exposure/guard.sh
python3 observe.py "$@"
