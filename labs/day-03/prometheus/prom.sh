#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 1 ]]
: "${SESSION:?}" "${VSESSION:?}" "${SSESSION:?}" "${DSESSION:?}" "${LSESSION:?}" "${MSESSION:?}"
bash ../../day-01/exposure/guard.sh
case "$1" in prepare|create|final) bash ../fluentd/collect.sh final;; esac
python3 prom.py "$1" "$SESSION" "$MSESSION"
