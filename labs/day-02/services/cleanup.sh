#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash probe.sh cleanup
bash ../configuration/guard-start.sh
bash ../../day-01/deploy/check-order.sh
