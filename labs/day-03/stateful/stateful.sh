#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 4 ]]
bash ../../day-01/exposure/guard.sh
if [[ "$1" == create || "$1" == final ]]; then
  bash ../../day-02/day-end/check.sh "$2"
fi
python3 stateful.py "$@"
