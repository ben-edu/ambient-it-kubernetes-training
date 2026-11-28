#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 1 ]]
: "${SESSION:?}" "${VSESSION:?}" "${SSESSION:?}" "${DSESSION:?}" "${LSESSION:?}"
bash ../../day-01/exposure/guard.sh
if [[ "$1" == plan || "$1" == final ]]; then
  bash ../postgresql/db.sh final "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
fi
python3 collect.py "$1" "$SESSION" "$LSESSION"
