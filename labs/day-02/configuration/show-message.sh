#!/usr/bin/env bash
# Read-only GET /info in the one active Ready Catalogue Pod.
set -euo pipefail
cd "$(dirname "$0")"
bash ../../day-01/exposure/guard.sh
python3 - <<'PY'
import json, subprocess
base = ['kubectl','--context','k3d-cloudshop-k8s','-n','cloudshop']
def run(*args):
    return subprocess.check_output(base+list(args), text=True, timeout=20)
pods = json.loads(run('get','pods','-l','app=catalogue','-o','json'))['items']
active = [p for p in pods if not p['metadata'].get('deletionTimestamp')]
if len(active) != 1 or not any(c['type']=='Ready' and c['status']=='True' for c in active[0]['status'].get('conditions', [])):
    raise SystemExit('STOP: un Pod Catalogue actif et Ready attendu')
p = active[0]
name = p['metadata']['name']
statuses = p['status']['containerStatuses']
if len(statuses)!=1 or statuses[0]['name']!='catalogue':
    raise SystemExit('STOP: conteneur Catalogue inattendu')
code = "import json,urllib.request; r=urllib.request.build_opener(urllib.request.ProxyHandler({})).open('http://127.0.0.1:8080/info',timeout=5); d=json.load(r); print(json.dumps({k:d[k] for k in ('component','version','instance','shop_message')}))"
info = json.loads(run('exec',name,'-c','catalogue','--','python','-c',code))
if info['component']!='catalogue' or info['version']!='1.0' or info['instance']!=name:
    raise SystemExit('STOP: identité/version inattendue')
print('CATALOGUE', name, p['metadata']['uid'], p['spec']['nodeName'], statuses[0]['imageID'])
print('INFO',json.dumps(info,ensure_ascii=False))
PY
