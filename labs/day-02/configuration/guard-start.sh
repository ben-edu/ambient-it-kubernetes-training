#!/usr/bin/env bash
# Read-only; dedicated class VM only. No mutation here.
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
python3 - <<'PY'
import json, runpy
r = runpy.run_path('../../day-01/recovery/recover-one.py')
state = r['snapshot']()
cmd = r['command']
require = r['require']
d = json.loads(cmd('get', 'deployment', 'catalogue', '-o', 'json'))
c = d['spec']['template']['spec']['containers']
require(len(c) == 1 and c[0]['name'] == 'catalogue' and c[0].get('env', []) == [{'name':'ORDERS_URL','value':'http://commandes:8080'}] and not c[0].get('envFrom'), 'Catalogue: configuration initiale inattendue')
for kind, name in [('configmap','cloudshop-config'), ('secret','cloudshop-training-secret'), ('pod','cloudshop-secret-probe')]:
    require(not cmd('get',kind,name,'--ignore-not-found','-o','name').strip(), 'Collision: '+kind+'/'+name)
print('CONFIG_START_OBJECTS', json.dumps(state, sort_keys=True))
PY
