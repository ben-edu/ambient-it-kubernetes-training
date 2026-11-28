#!/usr/bin/env bash
# CLASS: one controlled Pod deletion, dedicated DaaS only.
set -euo pipefail
cd "$(dirname "$0")"
bash ../exposure/guard.sh
exec python3 recover-one.py
