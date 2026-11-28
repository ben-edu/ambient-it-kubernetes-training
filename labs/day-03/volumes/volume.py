"""J3-AM-02, dedicated VM; no PVC/PV deletion. Execute via volume.sh."""
import json,os,runpy,shlex,subprocess,sys,time,uuid
from pathlib import Path
BASE=Path(__file__).resolve().parent
NS='cloudshop-volumes'; CLAIM='data-volumes'; DEP='volumes'
LABEL='training.cloudshop/sequence'; TAG='j3-am-02'; IMAGE='docker.io/library/cloudshop-catalogue:1.0'
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def k(*args,timeout=25):
    return subprocess.check_output(['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s',*args],text=True,timeout=timeout)
def obj(*args): return json.loads(k(*args,'-o','json'))
def uid(o): return o['metadata']['uid']
def name(o): return o['metadata']['name']
def owned(o,kind,u): return any(x.get('controller') is True and x['kind']==kind and x['uid']==u for x in o['metadata'].get('ownerReferences',[]))
def private(path,prefix):
    p=Path(path).resolve(); require(p.parent==Path.home().resolve() and p.name.startswith(prefix) and p.is_dir() and p.stat().st_uid==os.getuid() and p.stat().st_mode & 0o077==0,'Session privée attendue'); return p
def save(p,data):
    with p.open('x') as f: json.dump(data,f,sort_keys=True)
def load(p): return json.loads(p.read_text())
def show(tag,data): print(tag,json.dumps(data,ensure_ascii=False,sort_keys=True),flush=True)
def base_ok(git):
    s=runpy.run_path(str(BASE/'../../day-01/recovery/recover-one.py'))['snapshot']()
    require(s==load(git/'baseline.json'),'Base CloudShop différente')
def claim_obj(ids):
    ns=obj('get','ns',NS); c=obj('-n',NS,'get','pvc',CLAIM)
    require(uid(ns)==ids['ns'] and uid(c)==ids['claim'] and not ns['metadata'].get('deletionTimestamp') and not c['metadata'].get('deletionTimestamp'),'Identité namespace/PVC changée')
    s=c['spec']; require(c['metadata'].get('labels',{}).get(LABEL)==TAG and s['storageClassName']=='local-path' and s['accessModes']==['ReadWriteOnce'] and s['resources']['requests']['storage']=='1Gi' and s.get('volumeMode','Filesystem')=='Filesystem','PVC inattendu')
    return c
def pending(ids):
    c=claim_obj(ids); require(c.get('status',{}).get('phase')=='Pending' and not c['spec'].get('volumeName'),'PVC non Pending avant consommateur')
    require(not obj('get','pv')['items'] and len(obj('get','pvc','-A')['items'])==1 and not obj('-n',NS,'get','deploy,pods,rs,svc')['items'],'Objets inattendus avant consommateur')
    return c
def ready(p): return not p['metadata'].get('deletionTimestamp') and p.get('status',{}).get('phase')=='Running' and any(c['type']=='Ready' and c['status']=='True' for c in p['status'].get('conditions',[]))
def state(ids,extra_pairs=()):
    c=claim_obj(ids); require(c['status']['phase']=='Bound','PVC non Bound')
    v=obj('get','pv',c['spec']['volumeName']); s=v['spec']; ref=s['claimRef']
    require(v['status']['phase']=='Bound' and not v['metadata'].get('deletionTimestamp') and (ref['namespace'],ref['name'],ref['uid'])==(NS,CLAIM,uid(c)) and s['storageClassName']=='local-path' and s['persistentVolumeReclaimPolicy']=='Delete' and s['accessModes']==['ReadWriteOnce'] and s['capacity']['storage']=='1Gi' and s.get('volumeMode','Filesystem')=='Filesystem','PV inattendu')
    require(bool(s.get('hostPath') or s.get('local')) and bool(s.get('nodeAffinity',{}).get('required')),'Stockage local/affinité attendus')
    pairs=[(NS,CLAIM,uid(c),name(v),uid(v)),*extra_pairs]
    require({(x['metadata']['namespace'],name(x),uid(x)) for x in obj('get','pvc','-A')['items']}=={p[:3] for p in pairs} and {(name(x),uid(x)) for x in obj('get','pv')['items']}=={p[3:] for p in pairs},'Inventaire volumes inattendu')
    ds=obj('-n',NS,'get','deploy')['items']; require(len(ds)==1 and name(ds[0])==DEP and uid(ds[0])==ids['dep'],'Deployment inattendu'); d=ds[0]; st=d.get('status',{})
    require(d['spec']['replicas']==1 and d['spec']['selector']=={'matchLabels':{LABEL:TAG}} and st.get('observedGeneration',0)>=d['metadata']['generation'] and all(st.get(x)==1 for x in ('replicas','updatedReplicas','readyReplicas','availableReplicas')),'Deployment non convergé')
    rs=[r for r in obj('-n',NS,'get','rs')['items'] if owned(r,'Deployment',uid(d)) and r['spec'].get('replicas',0)>0]; require(len(rs)==1,'ReplicaSet inattendu')
    ps=obj('-n',NS,'get','pods')['items']; require(len(ps)==1 and ready(ps[0]) and owned(ps[0],'ReplicaSet',uid(rs[0])),'Pod non convergé'); p=ps[0]; spec=p['spec']
    require(p['metadata'].get('labels',{}).get(LABEL)==TAG and len(spec['containers'])==1 and spec['containers'][0]['name']=='test' and spec['containers'][0]['image']==IMAGE and spec['containers'][0]['imagePullPolicy']=='Never' and spec.get('automountServiceAccountToken') is False,'Pod inattendu')
    vols={x['name']:x for x in spec['volumes']}; mounts={x['name']:x['mountPath'] for x in spec['containers'][0]['volumeMounts']}
    require(set(vols)=={'data','temporaire'} and vols['data']['persistentVolumeClaim']['claimName']==CLAIM and 'emptyDir' in vols['temporaire'] and mounts=={'data':'/data','temporaire':'/temporaire'} and not obj('-n',NS,'get','svc')['items'],'Montages/Service inattendus')
    return {'ns':uid(obj('get','ns',NS)),'claim':uid(c),'pv':uid(v),'pv_name':name(v),'affinity':s['nodeAffinity'],'dep':uid(d),'rs':uid(rs[0]),'generation':d['metadata']['generation'],'pod':name(p),'pod_uid':uid(p),'node':spec['nodeName'],'restarts':sum(x['restartCount'] for x in p['status']['containerStatuses'])}
def compare(old,new):
    require(all(new[k]==old[k] for k in ('ns','claim','pv','pv_name','affinity','dep','rs','generation','node')),'PVC/PV/owner/node différent')
    require(new['pod_uid']!=old['pod_uid'] and new['pod']!=old['pod'],'Nouveau Pod non prouvé')
def wait_state(ids,old=None):
    deadline=time.monotonic()+120
    while True:
        try:
            s=state(ids)
            if old is not None: compare(old,s)
            return s
        except (RuntimeError,subprocess.CalledProcessError) as e:
            if time.monotonic()>=deadline: raise
            print('WAIT',e,flush=True); time.sleep(2)
def files(s,marker,phase):
    cmd={'write':'set -e; test ! -e /data/marker.txt; test ! -e /temporaire/marker.txt; printf "%s" "$1" > /data/marker.txt; printf "%s" "$1" > /temporaire/marker.txt; cat /data/marker.txt; echo; cat /temporaire/marker.txt; echo', 'before':'set -e; cat /data/marker.txt; echo; cat /temporaire/marker.txt; echo', 'after':'set -e; cat /data/marker.txt; echo; test ! -e /temporaire/marker.txt; echo EMPTYDIR_ABSENT'}[phase]
    args=['-n',NS,'exec',s['pod'],'-c','test','--','sh','-ec',cmd,'sh',marker]
    print('ACTION',shlex.join(['kubectl',*args]),flush=True); out=k(*args).splitlines()
    expected=[marker,marker] if phase!='after' else [marker,'EMPTYDIR_ABSENT']; require(out==expected,'Contenu fichiers inattendu'); show('FILES_'+phase.upper(),out)
def main():
    mode,git_arg,session_arg=sys.argv[1:]; git=private(git_arg,'gitops.'); session=private(session_arg,'volumes.'); base_ok(git)
    path=session/'ids.json'; before=session/'before.json'; markerfile=session/'marker.json'; deletion=session/'delete-attempt.json'; after=session/'after.json'
    if mode=='claim':
        require(not list(session.iterdir()),'Session non vide'); require(not k('get','ns',NS,'--ignore-not-found','-o','name').strip(),'Namespace volumes présent')
        require(not obj('get','pv')['items'] and not obj('get','pvc','-A')['items'],'Volumes déjà présents')
        for n in ('server-0','agent-0','agent-1'):
            rows=subprocess.check_output(['docker','exec','k3d-cloudshop-k8s-'+n,'ctr','-n','k8s.io','images','ls'],text=True,timeout=20).splitlines(); require(any(l.split() and l.split()[0]==IMAGE and 'linux/amd64' in l for l in rows),'Image absente '+n)
        require(input('Confirmer CREER VOLUMES : ')=='CREER VOLUMES','Annulé'); base_ok(git)
        require(not k('get','ns',NS,'--ignore-not-found','-o','name').strip() and not obj('get','pv')['items'] and not obj('get','pvc','-A')['items'],'Collision avant création')
        ns=obj('create','namespace',NS); save(session/'namespace.json',{'ns':uid(ns)}); show('NAMESPACE_CREATED',{'ns':uid(ns)})
        c=obj('create','-f','pvc.yaml'); ids={'ns':uid(ns),'claim':uid(c)}; save(path,ids); show('CLAIM_CREATED',ids)
        deadline=time.monotonic()+20
        while True:
            try: pending(ids); break
            except RuntimeError:
                if time.monotonic()>=deadline: raise
                time.sleep(1)
        show('PVC_PENDING',ids); return
    ids=load(path)
    if mode=='deploy':
        require(not (session/'deployment.json').exists(),'Déjà créé'); pending(ids); require(input('Confirmer CREER POD VOLUMES : ')=='CREER POD VOLUMES','Annulé'); base_ok(git); pending(ids)
        d=obj('create','-f','deployment.yaml'); save(session/'deployment.json',{'dep':uid(d)}); show('DEPLOYMENT_CREATED',{'dep':uid(d)}); return
    ids.update(load(session/'deployment.json'))
    if mode=='bound':
        require(not before.exists(),'Relevé initial déjà enregistré'); s=wait_state(ids); save(before,s); show('BOUND_BEFORE',s); return
    old=load(before)
    if mode=='write':
        require(not markerfile.exists() and not deletion.exists(),'Écriture déjà tentée'); require(state(ids)==old,'État changé avant écriture'); marker='CLOUDSHOP-'+uuid.uuid4().hex; save(markerfile,marker); files(old,marker,'write'); require(state(ids)==old,'État changé pendant écriture'); save(session/'written.json',True); return
    marker=load(markerfile); require(load(session/'written.json') is True,'Écriture non prouvée')
    if mode=='replace':
        require(not deletion.exists(),'Suppression déjà tentée'); require(state(ids)==old,'État initial changé'); files(old,marker,'before')
        require(input('Confirmer SUPPRIMER '+old['pod']+' : ')=='SUPPRIMER '+old['pod'],'Annulé'); base_ok(git); require(state(ids)==old,'Cible changée avant suppression'); save(deletion,{'pod':old['pod'],'uid':old['pod_uid']}); print('ACTION kubectl delete pod',old['pod'],'-n',NS,flush=True); print(k('-n',NS,'delete','pod',old['pod'],'--timeout=90s',timeout=100),flush=True); save(session/'deleted.json',True); return
    require(load(session/'deleted.json') is True,'Suppression non confirmée')
    if mode=='verify':
        require(not after.exists(),'Vérification déjà enregistrée'); s=wait_state(ids,old); files(s,marker,'after'); require(state(ids)==s,'État changé pendant lecture'); base_ok(git); save(after,s); show('BOUND_AFTER',s); print('PERSISTENCE_FILES_MATCH',flush=True); return
    require(mode=='final','Mode inconnu'); s=load(after); require(state(ids)==s,'État final différent'); compare(old,s); files(s,marker,'after'); require(state(ids)==s,'État changé pendant lecture'); base_ok(git); show('VOLUME_RETAINED',s); print('J3_AM02_OBJECTS_FILES_MATCH',flush=True)
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver session, objets et données ; aucune relance aveugle.',file=sys.stderr); sys.exit(1)
