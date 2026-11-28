#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 1 ]]
: "${SESSION:?}" "${VSESSION:?}" "${SSESSION:?}" "${DSESSION:?}" "${LSESSION:?}" "${MSESSION:?}" "${TSESSION:?}" "${GSESSION:?}"
bash ../../day-01/exposure/guard.sh
case "$1" in
  inspect|events) python3 diagnostic.py "$1";;
  final) bash ../grafana/graf.sh final
         printf '%s\n' 'J3_PM05_CHAIN_RETURNED — lire les verdicts hérités, pas un PASS exhaustif';;
  *) printf '%s\n' 'STOP: mode inconnu' >&2; exit 2;;
esac
