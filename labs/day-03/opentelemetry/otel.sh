#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 1 ]]
: "${SESSION:?}" "${VSESSION:?}" "${SSESSION:?}" "${DSESSION:?}" "${LSESSION:?}" "${MSESSION:?}" "${TSESSION:?}"
bash ../../day-01/exposure/guard.sh
case "$1" in prepare|final) bash ../prometheus/prom.sh final;; esac
python3 otel.py "$1" "$SESSION" "$TSESSION"
