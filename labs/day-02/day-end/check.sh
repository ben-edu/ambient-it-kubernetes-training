#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ "$#" == 1 ]]
bash ../configuration/guard-start.sh
[[ -z "$(ss -lntH 'sport = :18083')" ]]
python3 check.py "$1"
