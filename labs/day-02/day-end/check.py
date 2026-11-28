"""J2-PM-05: read-only structural end-of-day gate; no HTTP/exec/patch/wait."""
import json, os, runpy, sys
from pathlib import Path
import yaml
BASE=Path(__file__).resolve().parent
LOG='cloudshop-logging'
NODES={'k3d-cloudshop-k8s-'+n for n in ('server-0','agent-0','agent-1')}

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def ready(p):
    return not p['metadata'].get('deletionTimestamp') and p['status'].get('phase')=='Running' and any(c['type']=='Ready' and c['status']=='True' for c in p['status'].get('conditions',[]))

def logging_state(obj,owned):
    ds=obj('-n',LOG,'get','ds','fluentd-collector'); d=obj('-n',LOG,'get','deploy','fluentd-receiver'); sv=obj('-n',LOG,'get','svc','fluentd-receiver'); cm=obj('-n',LOG,'get','cm','fluentd-config')
    expected=next(x['data'] for x in yaml.safe_load_all((BASE/'../logging/fluentd.yaml').read_text()) if x['kind']=='ConfigMap')
    require(cm['data']==expected,'Configuration Fluentd différente du J2')
    require(all(ds['status'].get(x)==3 for x in ('desiredNumberScheduled','currentNumberScheduled','updatedNumberScheduled','numberReady')) and ds['status'].get('observedGeneration',0)>=ds['metadata']['generation'],'Collecteurs non convergés')
    require(d['spec']['replicas']==1 and all(d['status'].get(x)==1 for x in ('replicas','updatedReplicas','readyReplicas','availableReplicas')) and d['status'].get('observedGeneration',0)>=d['metadata']['generation'],'Receiver non convergé')
    s=sv['spec']; require(s['type']=='ClusterIP' and not s.get('externalIPs') and s.get('selector')=={'app':'fluentd-receiver'} and len(s['ports'])==1 and s['ports'][0]['port']==s['ports'][0]['targetPort']==24224,'Service logging inattendu')
    ps=obj('-n',LOG,'get','pods')['items']; require(len(ps)==4 and all(ready(p) for p in ps),'Quatre Pods logging prêts attendus')
    collectors=[p for p in ps if owned(p,'DaemonSet',ds['metadata']['uid'])]; require(len(collectors)==3 and {p['spec']['nodeName'] for p in collectors}==NODES,'Placement collecteurs inattendu')
    rs=[r for r in obj('-n',LOG,'get','rs')['items'] if owned(r,'Deployment',d['metadata']['uid']) and r['spec'].get('replicas',0)>0]; require(len(rs)==1,'ReplicaSet receiver inattendu')
    receivers=[p for p in ps if owned(p,'ReplicaSet',rs[0]['metadata']['uid'])]; require(len(receivers)==1,'Pod receiver inattendu')
    return {'collector_nodes':sorted(p['spec']['nodeName'] for p in collectors),'receiver':receivers[0]['metadata']['name'],'scope':'cloudshop only','transport_proof':'not retested'}

def main():
    require(len(sys.argv)==2,'SESSION GitOps requise'); session=Path(sys.argv[1]).resolve()
    require(session.parent==Path.home().resolve() and session.name.startswith('gitops.') and session.is_dir() and session.stat().st_uid==os.getuid() and session.stat().st_mode & 0o077==0,'SESSION GitOps privée attendue')
    baseline=json.loads((session/'baseline.json').read_text()); ids=json.loads((session/'ids.json').read_text())
    g=runpy.run_path(str(BASE/'../gitops/classroom/gitops.py'))
    require(g['snapshot']()==baseline,'CloudShop diffère du début GitOps')
    print('BASE_OBJECTS_MATCH',json.dumps(baseline,sort_keys=True),flush=True)
    runpy.run_path(str(BASE/'../releases/release.py'))['absent']()
    obj=g['obj']; k=g['k']; nodes=obj('get','nodes')['items']; require({n['metadata']['name'] for n in nodes}==NODES and all(any(c['type']=='Ready' and c['status']=='True' for c in n['status'].get('conditions',[])) for n in nodes),'Nodes non prêts')
    require(not k('-n','cloudshop','get','job/lab-calcul','rs/lab-workers','ds/lab-agents','--ignore-not-found','-o','name').strip(),'Contrôleurs temporaires présents')
    require(not k('-n','cloudshop','get','svc/catalogue-nodeport','svc/commandes-headless','--ignore-not-found','-o','name').strip(),'Services temporaires présents')
    g['argo_ready'](); current,pods=g['state'](1); require(current==ids,'Identités GitOps différentes')
    print('GITOPS_OBJECTS_MATCH',g['REVS'][1],json.dumps(current),json.dumps(pods),flush=True)
    print('LOGGING_OBJECTS_MATCH',json.dumps(logging_state(obj,g['owned'])),flush=True)
    require(g['snapshot']()==baseline and g['state'](1)==(current,pods),'Dérive durant observation')
    print('J2_END_OBJECTS_MATCH — preuves fonctionnelles à relire séparément',flush=True)

if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver les relevés ; aucun correctif automatique.',file=sys.stderr); sys.exit(1)
