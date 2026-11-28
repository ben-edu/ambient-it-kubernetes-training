#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash ../configuration/guard-start.sh
bash probe.sh start
