"""J2-PM-04 — guarded, read-only public Git releases; dedicated VM only."""
import hashlib,json,os,runpy,subprocess,sys,time
from pathlib import Path
import yaml
BASE=Path(__file__).resolve().parent
ROOT=Path.home()/'cloudshop-lab'; CACHE=ROOT/'cache'
URL='https://github.com/ben-edu/cloudshop-gitops-lab.git'
REVS=('70d6dfd50ce2437d1be3be759346b0ee83a65740','fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241')
BLOBS=('8c73f2ada9d30be50d0a1831d98817dc4700d259','717b22fa58c1eceb6ad1a6efa65e067b3418f475')
ARGO='argocd'; NS='cloudshop-gitops'; APP=NS
SHA='22b404352546b3bd000cd8354de793e8ca748fc8f3b2798cefe397dc4cafef27'
IMAGE='docker.io/library/cloudshop-commandes:1.0'
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def run(*args,timeout=30,**kw): return subprocess.check_output(args,text=True,timeout=timeout,**kw)
def k(*args,timeout=30): return run('kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s',*args,timeout=timeout)
def obj(*args): return json.loads(k(*args,'-o','json'))
def uid(o): return o['metadata']['uid']
def name(o): return o['metadata']['name']
def owned(o,kind,u): return any(x.get('controller') is True and x['kind']==kind and x['uid']==u for x in o['metadata'].get('ownerReferences',[]))
def absent(kind,n): require(not k('get',kind,n,'--ignore-not-found','-o','name').strip(),'Collision '+n)
def snapshot(): return runpy.run_path(str(BASE/'../../../day-01/recovery/recover-one.py'))['snapshot']()
def manifest():
    p=CACHE/'argocd-v3.6.3.yaml'; b=p.read_bytes(); require(hashlib.sha256(b).hexdigest()==SHA,'Manifeste Argo non conforme')
    docs=[d for d in yaml.safe_load_all(b) if d]; refs=set()
    for d in docs:
        require(d['metadata'].get('namespace',ARGO)==ARGO,'Namespace manifeste inattendu')
        if d['kind'] in ('Deployment','StatefulSet','DaemonSet','Job'):
            spec=d['spec']['template']['spec']
            for key in ('containers','initContainers'):
                for c in spec.get(key,[]): refs.add(c['image']); c['imagePullPolicy']='Never'
    require(refs,'Images Argo absentes'); return docs,sorted(refs)
def node_ref(ref):
    first=ref.split('/')[0]
    return ref if '/' in ref and ('.' in first or ':' in first or first=='localhost') else 'docker.io/'+(ref if '/' in ref else 'library/'+ref)
def cache(import_images=False):
    _,refs=manifest(); lock=json.loads((CACHE/'versions.lock.json').read_text()); byref={x['ref']:x for x in lock}
    for ref in refs:
        i=json.loads(run('docker','image','inspect',ref))[0]
        require(ref in byref and i['Id']==byref[ref]['id'] and i['Architecture']=='amd64','Cache host inattendu '+ref)
    for node in ('server-0','agent-0','agent-1'):
        target='k3d-cloudshop-k8s-'+node
        if import_images:
            with subprocess.Popen(['docker','image','save','--platform','linux/amd64',*refs],stdout=subprocess.PIPE) as p:
                try: subprocess.run(['docker','exec','-i',target,'ctr','-n','k8s.io','images','import','--platform','linux/amd64','-'],stdin=p.stdout,check=True,timeout=300)
                finally: p.stdout.close()
                require(p.wait(timeout=30)==0,'docker save a échoué')
        rows=run('docker','exec',target,'ctr','-n','k8s.io','images','ls').splitlines()
        for ref in refs: require(any(l.split() and l.split()[0]==node_ref(ref) and 'linux/amd64' in l for l in rows),'Image node absente '+node+':'+ref)
    print('ARGO_CACHE_TAGS_OK',refs,flush=True)
def clone(session):
    env=dict(os.environ,GIT_CONFIG_GLOBAL='/dev/null',GIT_CONFIG_SYSTEM='/dev/null',GIT_TERMINAL_PROMPT='0')
    repo=session/'repo'; run('git','-c','credential.helper=','clone','--no-checkout',URL,str(repo),timeout=90,env=env)
    for rev,blob in zip(REVS,BLOBS):
        require(run('git','-C',str(repo),'rev-parse',rev+':workloads/commandes.yaml').strip()==blob,'Blob Git incorrect')
        require(run('git','-C',str(repo),'ls-tree','-r','--name-only',rev,'workloads').splitlines()==['workloads/commandes.yaml'],'Périmètre Git inattendu')
    print(run('git','-C',str(repo),'diff',*REVS,'--','workloads/commandes.yaml'),flush=True)
def start(session):
    absent('namespace',ARGO); absent('namespace',NS)
    runpy.run_path(str(BASE/'../../releases/release.py'))['absent']()
    docs,_=manifest(); cache()
    kinds={'CustomResourceDefinition':'crd','ClusterRole':'clusterrole','ClusterRoleBinding':'clusterrolebinding'}
    existing={(d['kind'],name(d)) for d in obj('get','crd,clusterrole,clusterrolebinding')['items']}
    require(not existing.intersection((d['kind'],name(d)) for d in docs if d['kind'] in kinds),'Objet Argo cluster préexistant')
    clone(session)
    with (session/'argocd-offline.yaml').open('x') as f: yaml.safe_dump_all(docs,f,sort_keys=False)
    with (session/'baseline.json').open('x') as f: json.dump(snapshot(),f,sort_keys=True)
    print('GITOPS_START_OK',session,flush=True)
def argo_ready():
    pods=obj('-n',ARGO,'get','pods')['items']; require(len(pods)==7,'Sept Pods Argo attendus')
    require(all(p['status']['phase']=='Running' and not p['metadata'].get('deletionTimestamp') and any(c['type']=='Ready' and c['status']=='True' for c in p['status'].get('conditions',[])) for p in pods),'Pods Argo non prêts')
    sv=obj('-n',ARGO,'get','svc')['items']; require(sv and all(s['spec']['type']=='ClusterIP' and not s['spec'].get('externalIPs') for s in sv),'Exposition Argo inattendue')
    print('ARGO_READY',[(name(p),p['spec']['nodeName']) for p in pods],flush=True)
def application():
    a=obj('-n',ARGO,'get','application',APP); s=a['spec']; pol=s.get('syncPolicy',{}).get('automated',{})
    require(s['project']==APP and s['source']=={'repoURL':URL,'path':'workloads','targetRevision':s['source']['targetRevision']} and s['destination']=={'server':'https://kubernetes.default.svc','namespace':NS},'Périmètre Application inattendu')
    require(s['source']['targetRevision'] in REVS and pol.get('selfHeal') is True and not pol.get('prune') and pol.get('enabled',True) is not False,'Politique inattendue')
    p=obj('-n',ARGO,'get','appproject',APP)['spec']; require(p['sourceRepos']==[URL] and p['destinations']==[s['destination']] and not p.get('clusterResourceWhitelist') and {(x['group'],x['kind']) for x in p['namespaceResourceWhitelist']}=={('apps','Deployment'),('','Service')},'Projet inattendu')
    return a
def state(index):
    a=application(); st=a.get('status',{}); count=index+1; rev=REVS[index]
    require(a['spec']['source']['targetRevision']==rev,'Révision désirée inattendue')
    require(st.get('sync',{}).get('revision')==rev and st['sync'].get('status')=='Synced' and st.get('health',{}).get('status')=='Healthy','Argo pas Synced Healthy sur SHA attendu')
    require({(x['kind'],x['name'],x.get('namespace')) for x in st.get('resources',[])}=={('Deployment','commandes',NS),('Service','commandes',NS)},'Ressources Argo inattendues')
    ds=obj('-n',NS,'get','deployments')['items']; sv=obj('-n',NS,'get','svc')['items']; require(len(ds)==len(sv)==1 and name(ds[0])==name(sv[0])=='commandes','Objets GitOps inattendus')
    d=ds[0]; s=sv[0]; ds=d['spec']; status=d['status']; require(ds['replicas']==count and status.get('observedGeneration',0)>=d['metadata']['generation'] and all(status.get(x)==count for x in ('replicas','updatedReplicas','readyReplicas','availableReplicas')),'Deployment non convergé')
    require(ds['selector']=={'matchLabels':{'app':'commandes'}} and ds['template']['metadata']['labels']=={'app':'commandes'} and [c['image'] for c in ds['template']['spec']['containers']]==[IMAGE],'Template inattendu')
    rs=[r for r in obj('-n',NS,'get','rs')['items'] if owned(r,'Deployment',uid(d)) and r['spec'].get('replicas',0)>0]; require(len(rs)==1,'RS actif inattendu')
    pods=obj('-n',NS,'get','pods')['items']; require(len(pods)==count and all(owned(p,'ReplicaSet',uid(rs[0])) and not p['metadata'].get('deletionTimestamp') and p['status']['phase']=='Running' and any(c['type']=='Ready' and c['status']=='True' for c in p['status'].get('conditions',[])) and [c['image'] for c in p['spec']['containers']]==[IMAGE] for p in pods),'Pods inattendus')
    spec=s['spec']; require(spec['type']=='ClusterIP' and spec['selector']=={'app':'commandes'} and not spec.get('externalIPs') and spec['clusterIP'] not in ('None','',None) and len(spec['ports'])==1 and spec['ports'][0]['port']==spec['ports'][0]['targetPort']==8080,'Service GitOps inattendu')
    actual={name(p):(uid(p),p['status']['podIP']) for p in pods}; endpoints={}
    for sl in obj('-n',NS,'get','endpointslices','-l','kubernetes.io/service-name=commandes')['items']:
        require(owned(sl,'Service',uid(s)),'Slice hors Service')
        for e in sl['endpoints']:
            if e.get('conditions',{}).get('ready') is not True or e.get('conditions',{}).get('terminating'): continue
            t=e.get('targetRef',{}); n=t.get('name'); require(t.get('kind')=='Pod' and n in actual and t.get('uid')==actual[n][0] and actual[n][1] in e['addresses'],'Endpoint inattendu'); endpoints[n]=actual[n]
    require(endpoints==actual,'Endpoints incomplets')
    return {'application':uid(a),'deployment':uid(d),'service':uid(s),'ip':spec['clusterIP']},actual
PROBE='''import json,urllib.request
u=urllib.request.build_opener(urllib.request.ProxyHandler({}))
q=urllib.request.Request('http://commandes.cloudshop-gitops.svc.cluster.local:8080/internal/orders',data=b'{"product":{"id":"P01","price_cents":2500},"quantity":2}',headers={'Content-Type':'application/json'})
with u.open(q,timeout=5) as r: print(json.dumps({'http':r.status,'body':json.load(r)},ensure_ascii=False))'''
def valid(data,pods):
    d=data['body']; return data['http']==200 and d['product_id']=='P01' and d['quantity']==2 and d['total_cents']==5000 and d['order_version']=='1.0' and d['order_instance'] in pods and d['message']=='Commande simulée acceptée'
def wait(index,ids=None):
    deadline=time.monotonic()+180
    while True:
        try: current,pods=state(index)
        except (RuntimeError,subprocess.CalledProcessError) as e:
            if time.monotonic()>=deadline: raise
            print('WAIT',e,flush=True); time.sleep(3); continue
        break
    require(ids is None or current==ids,'Identités GitOps changées')
    result=json.loads(k('-n','cloudshop','exec','deploy/catalogue','-c','catalogue','--','python','-c',PROBE)); require(valid(result,pods),'Contrat GitOps incorrect')
    require(state(index)==(current,pods),'Etat changé pendant probe')
    print('GITOPS_STATE',REVS[index],'Synced Healthy',json.dumps(current),json.dumps(pods),json.dumps(result,ensure_ascii=False),flush=True); return current

def patch(kind,ns,n,o,path,old,new):
    body=[{'op':'test','path':'/metadata/uid','value':uid(o)},{'op':'test','path':'/metadata/resourceVersion','value':o['metadata']['resourceVersion']},{'op':'test','path':path,'value':old},{'op':'replace','path':path,'value':new}]
    print('PATCH',kind,ns,n,json.dumps(body),flush=True)
    return json.loads(k('-n',ns,'patch',kind,n,'--type=json','-p',json.dumps(body),'-o','json'))
def main():
    mode=sys.argv[1]
    if mode=='cache': require(len(sys.argv)==2,'Mode PREP'); cache(True); return
    require(len(sys.argv)==3,'Mode SESSION requis'); session=Path(sys.argv[2]).resolve()
    require(session.parent==Path.home().resolve() and session.name.startswith('gitops.') and session.is_dir() and session.stat().st_uid==os.getuid() and session.stat().st_mode & 0o077==0,'Session privée attendue')
    if mode=='start': start(session); return
    baseline=json.loads((session/'baseline.json').read_text()); argo_ready()
    require(snapshot()==baseline,'CloudShop principal a changé avant action')
    if mode=='ready': return
    f=session/'ids.json'
    if mode=='initial':
        require(not f.exists(),'Session déjà enregistrée'); ids=wait(0)
        with f.open('x') as out: json.dump(ids,out)
    else:
        ids=json.loads(f.read_text()); require(mode in ('advance','drift','final'),'Mode inconnu')
        if mode=='advance':
            wait(0,ids); require(snapshot()==baseline,'CloudShop principal a changé avant patch'); a=application(); require(uid(a)==ids['application'],'UID Application changé')
            patch('application',ARGO,APP,a,'/spec/source/targetRevision',REVS[0],REVS[1]); wait(1,ids)
        elif mode=='drift':
            wait(1,ids); require(snapshot()==baseline,'CloudShop principal a changé avant patch'); d=obj('-n',NS,'get','deploy','commandes'); require(uid(d)==ids['deployment'],'UID Deployment changé')
            changed=patch('deployment',NS,'commandes',d,'/spec/replicas',2,1); require(changed['spec']['replicas']==1,'Dérive non constatée'); print('DRIFT_ACCEPTED',changed['metadata']['resourceVersion'],flush=True); wait(1,ids)
        else: wait(1,ids)
    require(snapshot()==baseline,'CloudShop principal a changé'); print('BASE_UNCHANGED',flush=True)
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver les preuves, pas de relance aveugle.',file=sys.stderr); sys.exit(1)
