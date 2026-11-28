#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 1 ]]
: "${SESSION:?}" "${VSESSION:?}" "${SSESSION:?}" "${DSESSION:?}" "${LSESSION:?}" "${MSESSION:?}" "${TSESSION:?}" "${GSESSION:?}"
bash ../../day-01/exposure/guard.sh
unset GRAFANA_INCLUDED
case "$1" in
 prepare|create) bash ../opentelemetry/otel.sh final;;
 final) GRAFANA_INCLUDED=1 bash ../opentelemetry/otel.sh final;;
esac
python3 graf.py "$1" "$SESSION" "$MSESSION" "$GSESSION"
