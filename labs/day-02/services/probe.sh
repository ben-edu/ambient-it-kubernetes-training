#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
exec python3 probe.py "$@"
