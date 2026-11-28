#!/usr/bin/env bash
# PREP only, after J1 cluster creation, before class logging; no pull.
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
image=docker.io/library/fluentd:v1.19.4-debian-1.0
python3 - "$image" <<'PY'
import json,subprocess,sys
from pathlib import Path
ref=sys.argv[1]
lock=json.loads((Path.home()/'cloudshop-lab/cache/versions.lock.json').read_text())
entries=[x for x in lock if x['ref'] in (ref,ref.removeprefix('docker.io/library/'))]
assert len(entries)==1
image=json.loads(subprocess.check_output(['docker','image','inspect',ref]))[0]
assert image['Id']==entries[0]['id'] and image['Architecture']=='amd64'
PY
for n in server-0 agent-0 agent-1; do
  time docker image save --platform linux/amd64 "$image" | docker exec -i "k3d-cloudshop-k8s-$n" ctr -n k8s.io images import --platform linux/amd64 -
done
