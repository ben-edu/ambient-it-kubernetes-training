#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 3 ]]
bash ../../day-01/exposure/guard.sh
if [[ "$1" == claim ]]; then
  bash ../storage-intro/check.sh "$2"
elif [[ "$1" == final ]]; then
  bash ../../day-02/day-end/check.sh "$2"
fi
python3 volume.py "$@"
