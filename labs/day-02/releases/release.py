"""J2-PM-03: temporary release lane; execute only via release.sh on dedicated VM."""
import json, os, runpy, subprocess, sys, time
from pathlib import Path
BASE=Path(__file__).resolve().parent
CTX='k3d-cloudshop-k8s'; NS='cloudshop'
KEY='training.cloudshop/sequence'; COLOR='training.cloudshop/color'; TAG='j2-pm-03'
TARGETS={'blue':('deployment','release-blue'),'green':('deployment','release-green'),'service':('service','release-commandes')}
VERS={'blue':'1.0','green':'1.1'}; COUNTS={'blue':2,'green':1}

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def k(*args,timeout=20):
    return subprocess.check_output(['kubectl','--context',CTX,'-n',NS,'--request-timeout=15s',*args],text=True,timeout=timeout)

def obj(*args): return json.loads(k(*args,'-o','json'))
def uid(o): return o['metadata']['uid']
def name(o): return o['metadata']['name']
def owned(o,kind,u): return any(x.get('controller') is True and x.get('kind')==kind and x.get('uid')==u for x in o['metadata'].get('ownerReferences',[]))
def selector(mode): return {KEY:TAG} if mode=='canary' else {KEY:TAG,COLOR:mode}
def ready(p): return not p['metadata'].get('deletionTimestamp') and p['status'].get('phase')=='Running' and any(c['type']=='Ready' and c['status']=='True' for c in p['status'].get('conditions',[]))
def snapshot(): return runpy.run_path(str(BASE/'../../day-01/recovery/recover-one.py'))['snapshot']()

def absent():
    for kind,n in TARGETS.values(): require(not k('get',kind,n,'--ignore-not-found','-o','name').strip(),'Collision '+n)
    require(not obj('get','pods,deployments,rs,svc,jobs,ds','-l',KEY+'='+TAG)['items'],'Objets TP présents')
    require(not obj('get','endpointslices','-l','kubernetes.io/service-name=release-commandes')['items'],'EndpointSlice résiduelle')

def get_target(group,ids=None):
    kind,n=TARGETS[group]; o=obj('get',kind,n); m=o['metadata']
    require(m['namespace']==NS and name(o)==n and m.get('labels',{}).get(KEY)==TAG and not m.get('deletionTimestamp') and not m.get('ownerReferences'),'Identité TP inattendue')
    if ids is not None: require(uid(o)==ids[group],'UID changé '+n)
    return o

def topology(mode,ids=None):
    sv=get_target('service',ids); spec=sv['spec']
    require(spec['type']=='ClusterIP' and spec.get('selector')==selector(mode) and spec.get('clusterIP') not in ('None','',None) and not spec.get('externalIPs') and spec.get('sessionAffinity','None')=='None','Service TP inattendu')
    require(len(spec['ports'])==1 and spec['ports'][0]['port']==8080 and spec['ports'][0]['targetPort']==8080 and spec['ports'][0].get('protocol','TCP')=='TCP','Port TP inattendu')
    require(obj('get','svc','commandes')['spec']['selector']=={'app':'commandes'},'Service CloudShop modifié')
    if ids is not None: require(spec['clusterIP']==ids['service_ip'],'ClusterIP TP changée')
    rs=obj('get','rs')['items']; pods=obj('get','pods')['items']; groups={}; actual={'service':uid(sv),'service_ip':spec['clusterIP']}
    for g,v in VERS.items():
        d=get_target(g,ids); actual[g]=uid(d); s=d['spec']; st=d['status']; count=COUNTS[g]
        require(s['selector']=={'matchLabels':selector(g)} and s['template']['metadata']['labels']==selector(g) and s['replicas']==count and not s.get('paused'),'Selector/replicas TP inattendus')
        c=s['template']['spec']['containers']; image='docker.io/library/cloudshop-commandes:'+v
        require(len(c)==1 and c[0]['name']=='commandes' and c[0]['image']==image and c[0]['imagePullPolicy']=='Never','Image TP inattendue')
        require(st.get('observedGeneration',0)>=d['metadata']['generation'] and all(st.get(x)==count for x in ('replicas','updatedReplicas','readyReplicas','availableReplicas')),'Deployment TP non convergé')
        active=[r for r in rs if owned(r,'Deployment',uid(d)) and r['spec'].get('replicas',0)>0]
        require(len(active)==1 and active[0]['spec']['replicas']==count,'RS actif inattendu')
        ps=[p for p in pods if p['metadata'].get('labels',{}).get(KEY)==TAG and p['metadata']['labels'].get(COLOR)==g]
        require(len(ps)==count and all(ready(p) and owned(p,'ReplicaSet',uid(active[0])) and not p['metadata']['labels'].get('app') and [c['image'] for c in p['spec']['containers']]==[image] for p in ps),'Pods TP inattendus')
        groups[g]={name(p):{'uid':uid(p),'ip':p['status']['podIP'],'version':v} for p in ps}
    require(sum(p['metadata'].get('labels',{}).get(KEY)==TAG for p in pods)==3,'Pods TP supplémentaires')
    expected={n:p for g in (VERS if mode=='canary' else [mode]) for n,p in groups[g].items()}
    observed={}
    for sl in obj('get','endpointslices','-l','kubernetes.io/service-name=release-commandes')['items']:
        require(owned(sl,'Service',uid(sv)),'EndpointSlice hors Service TP')
        for e in sl['endpoints']:
            if e.get('conditions',{}).get('ready') is not True or e.get('conditions',{}).get('terminating',False): continue
            t=e.get('targetRef',{}); n=t.get('name')
            require(n in expected and t.get('kind')=='Pod' and t.get('uid')==expected[n]['uid'] and expected[n]['ip'] in e['addresses'],'Endpoint inattendu')
            observed[n]=t['uid']
    require(set(observed)==set(expected),'Endpoints prêts non convergés')
    return sv,actual,expected

def wait(mode,ids):
    end=time.monotonic()+35
    while True:
        try: return topology(mode,ids)
        except RuntimeError as e:
            if time.monotonic()>=end: raise
            print('OBSERVATION',e,flush=True); time.sleep(2)

def probe(mode,ids):
    sv,_,ps=wait(mode,ids)
    print('ENDPOINTS',mode,spec_summary(sv),json.dumps(ps),flush=True)
    cmd=['kubectl','--context',CTX,'-n',NS,'exec','-i','deploy/catalogue','-c','catalogue','--','python','-u','-',json.dumps({n:p['version'] for n,p in ps.items()}),'30' if mode=='canary' else '8']
    subprocess.run(cmd,input=(BASE/'sample.py').read_text(),text=True,check=True,timeout=140)
    sv2,_,ps2=topology(mode,ids)
    require(uid(sv2)==uid(sv) and sv2['spec']['clusterIP']==sv['spec']['clusterIP'] and ps2==ps,'Destinations changées pendant mesure')

def pretest_green(ids):
    g=get_target('green',ids)
    rs=[r for r in obj('get','rs')['items'] if owned(r,'Deployment',uid(g)) and r['spec'].get('replicas',0)>0]
    require(len(rs)==1,'RS green actif attendu')
    ps=[p for p in obj('get','pods','-l',KEY+'='+TAG+','+COLOR+'=green')['items'] if ready(p) and owned(p,'ReplicaSet',uid(rs[0]))]
    require(len(ps)==1,'Pod green prêt attendu')
    p=ps[0]; n=name(p)
    code="""import json,urllib.request
u=urllib.request.build_opener(urllib.request.ProxyHandler({}))
q=urllib.request.Request('http://127.0.0.1:8080/internal/orders',data=b'{"product":{"id":"P01","price_cents":2500},"quantity":2}',headers={'Content-Type':'application/json'})
with u.open(q,timeout=3) as r: print(json.dumps({'http':r.status,'body':json.load(r)},ensure_ascii=False))"""
    result=json.loads(k('exec',n,'-c','commandes','--','python','-c',code))
    valid=runpy.run_path(str(BASE/'sample.py'))['valid']
    require(result['http']==200 and valid(result['body'],{n:'1.1'}),'Pretest green incorrect')
    print('GREEN_PRETEST',n,uid(p),json.dumps(result,ensure_ascii=False),flush=True)

def spec_summary(sv): return {'uid':uid(sv),'ip':sv['spec']['clusterIP'],'selector':sv['spec']['selector']}

def main():
    require(len(sys.argv)==3,'Mode et dossier de session requis'); mode=sys.argv[1]; session=Path(sys.argv[2]).resolve()
    require(session.parent==Path.home().resolve() and session.name.startswith('release.') and session.is_dir() and session.stat().st_uid==os.getuid() and session.stat().st_mode & 0o077==0,'Dossier privé mktemp attendu')
    basefile=session/'baseline.json'; idsfile=session/'ids.json'
    if mode=='start':
        require(not basefile.exists() and not idsfile.exists(),'Session déjà utilisée'); absent()
        with basefile.open('x') as f: json.dump(snapshot(),f,sort_keys=True)
        print('RELEASE_START_OK',session); return
    baseline=json.loads(basefile.read_text())
    if mode=='record':
        require(not idsfile.exists(),'UID déjà enregistrés')
        sv,ids,_=wait('blue',None)
        with idsfile.open('x') as f: json.dump(ids,f,sort_keys=True)
        print('UID_CREATION',ids,flush=True); probe('blue',ids); return
    ids=json.loads(idsfile.read_text())
    if mode in ('green','canary','blue'):
        previous={'green':'blue','canary':'green','blue':'canary'}[mode]
        sv,_,_=topology(previous,ids)
        if mode=='green':
            pretest_green(ids)
            sv,_,_=topology(previous,ids)
        patch=[{'op':'test','path':'/metadata/uid','value':uid(sv)},{'op':'test','path':'/metadata/resourceVersion','value':sv['metadata']['resourceVersion']},{'op':'test','path':'/spec/selector','value':selector(previous)},{'op':'replace','path':'/spec/selector','value':selector(mode)}]
        print('PATCH release-commandes',json.dumps(patch),flush=True)
        print(k('patch','svc','release-commandes','--type=json','-p',json.dumps(patch)),end='',flush=True)
        probe(mode,ids); return
    require(mode=='cleanup','Mode inconnu'); topology('blue',ids)
    require(input('Confirmer par SUPPRIMER RELEASE TP : ')=='SUPPRIMER RELEASE TP','Confirmation refusée')
    for g in ('service','green','blue'):
        get_target(g,ids); kind,n=TARGETS[g]
        print(subprocess.check_output(['kubectl','--context',CTX,'-n',NS,'delete',kind,n,'--cascade=foreground','--timeout=45s'],text=True,timeout=55),end='',flush=True)
    absent(); require(snapshot()==baseline,'CloudShop diffère du snapshot initial')
    print('RELEASE_TP_RETIRES — vérifier ordre CloudShop')

if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver la session et les sorties ; aucune relance de mutation aveugle.',file=sys.stderr); sys.exit(1)
