#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 5 ]]
bash ../../day-01/exposure/guard.sh
case "$1" in prepare|final) bash ../../day-02/day-end/check.sh "$2";; esac
python3 db.py "$@"
