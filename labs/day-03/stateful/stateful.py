"""J3-AM-03; exclusive classroom VM. Never delete storage; no repair/retry writes."""
import json,runpy,shlex,subprocess,sys,time,uuid
from pathlib import Path
BASE=Path(__file__).resolve().parent
V=runpy.run_path(str(BASE/'../volumes/volume.py'))
require,k,obj,uid,name,owned,private,save,load,show,base_ok,ready=(V[x] for x in ('require','k','obj','uid','name','owned','private','save','load','show','base_ok','ready'))
NS='cloudshop-storage'; STS='stockage'; NAMES=('stockage-0','stockage-1'); LABEL='training.cloudshop/sequence'; TAG='j3-am-03'; IMAGE=V['IMAGE']
DOMAIN='stockage.cloudshop-storage.svc.cluster.local'
def retained(vs,extra=()):
    ids=load(vs/'ids.json'); ids.update(load(vs/'deployment.json'))
    old=load(vs/'before.json'); current=load(vs/'after.json'); V['compare'](old,current)
    require(load(vs/'written.json') is True and load(vs/'deleted.json') is True,'Preuve J3-AM-02 manquante')
    require(V['state'](ids,extra)==current,'Volume J3-AM-02 modifié')
    V['files'](current,load(vs/'marker.json'),'after')
    require(V['state'](ids,extra)==current,'Volume J3-AM-02 changé pendant lecture')

def fresh(vs):
    retained(vs)
    for ns in (NS,'cloudshop-db'):
        require(not k('get','ns',ns,'--ignore-not-found','-o','name').strip(),'Namespace déjà présent : '+ns)
    sc=obj('get','storageclass','local-path'); require(sc['provisioner']=='rancher.io/local-path' and sc['volumeBindingMode']=='WaitForFirstConsumer' and sc['reclaimPolicy']=='Delete','StorageClass différente')
    d=obj('-n','kube-system','get','deploy','local-path-provisioner'); st=d['status']; require(d['spec']['replicas']==1 and st.get('observedGeneration',0)>=d['metadata']['generation'] and all(st.get(x)==1 for x in ('readyReplicas','updatedReplicas','availableReplicas')),'Provisioner non prêt')

def pairs(s): return [(NS,p['claim_name'],p['claim'],p['pv_name'],p['pv']) for p in s['pods'].values()]
def state(ids):
    ns=obj('get','ns',NS); t=obj('-n',NS,'get','sts',STS); s=obj('-n',NS,'get','svc',STS)
    require(all(uid(o)==ids[z] and not o['metadata'].get('deletionTimestamp') for o,z in ((ns,'ns'),(t,'sts'),(s,'svc'))),'Identité namespace/StatefulSet/Service changée')
    spec=t['spec']; status=t['status']; require(spec['replicas']==2 and spec['serviceName']==STS and spec['podManagementPolicy']=='OrderedReady' and spec['persistentVolumeClaimRetentionPolicy']=={'whenDeleted':'Retain','whenScaled':'Retain'} and spec['selector']=={'matchLabels':{LABEL:TAG}},'Spec StatefulSet inattendue')
    require(status.get('observedGeneration',0)>=t['metadata']['generation'] and all(status.get(x)==2 for x in ('replicas','readyReplicas','currentReplicas','updatedReplicas')) and status.get('currentRevision')==status.get('updateRevision'),'StatefulSet non convergé')
    sv=s['spec']; require(sv['type']=='ClusterIP' and sv['clusterIP']=='None' and sv.get('selector')=={LABEL:TAG} and not sv.get('externalIPs') and not sv.get('publishNotReadyAddresses') and len(sv['ports'])==1 and sv['ports'][0]['port']==sv['ports'][0]['targetPort']==8080,'Service headless inattendu')
    require({name(x) for x in obj('-n',NS,'get','svc')['items']}=={STS} and {name(x) for x in obj('-n',NS,'get','sts')['items']}=={STS} and not obj('-n',NS,'get','deploy,rs,ds,job')['items'],'Contrôleurs inattendus')
    ps={name(p):p for p in obj('-n',NS,'get','pods')['items']}; cs={name(c):c for c in obj('-n',NS,'get','pvc')['items']}
    require(set(ps)==set(NAMES) and set(cs)=={'data-'+n for n in NAMES},'Pods/PVC attendus absents')
    out={}
    for n,p in ps.items():
        c=cs['data-'+n]; require(ready(p) and owned(p,'StatefulSet',uid(t)) and p['metadata']['labels'].get(LABEL)==TAG and p['metadata']['labels'].get('statefulset.kubernetes.io/pod-name')==n,'Pod non Ready ou mauvais propriétaire')
        pod=p['spec']; containers=pod['containers']; require(pod.get('hostname')==n and pod.get('subdomain')==STS and pod.get('automountServiceAccountToken') is False and len(containers)==1 and containers[0]['name']=='test' and containers[0]['image']==IMAGE and containers[0]['imagePullPolicy']=='Never','Identité ou image Pod inattendue')
        vols={x['name']:x for x in pod['volumes']}; require(set(vols)=={'data'} and vols['data']['persistentVolumeClaim']['claimName']==name(c) and {x['name']:x['mountPath'] for x in containers[0]['volumeMounts']}=={'data':'/data'},'Claim/mount inattendu')
        q=c['spec']; require(c['status']['phase']=='Bound' and not c['metadata'].get('deletionTimestamp') and q['storageClassName']=='local-path' and q['accessModes']==['ReadWriteOnce'] and q['resources']['requests']['storage']=='1Gi' and q.get('volumeMode','Filesystem')=='Filesystem','PVC inattendu')
        pv=obj('get','pv',q['volumeName']); z=pv['spec']; ref=z['claimRef']; require(pv['status']['phase']=='Bound' and not pv['metadata'].get('deletionTimestamp') and (ref['namespace'],ref['name'],ref['uid'])==(NS,name(c),uid(c)) and z['storageClassName']=='local-path' and z['accessModes']==['ReadWriteOnce'] and z['capacity']['storage']=='1Gi' and z['persistentVolumeReclaimPolicy']=='Delete' and z.get('volumeMode','Filesystem')=='Filesystem' and bool(z.get('local') or z.get('hostPath')) and bool(z.get('nodeAffinity',{}).get('required')),'PV inattendu')
        out[n]={'uid':uid(p),'node':pod['nodeName'],'ip':p['status']['podIP'],'claim_name':name(c),'claim':uid(c),'pv_name':name(pv),'pv':uid(pv),'affinity':z['nodeAffinity'],'restarts':sum(x['restartCount'] for x in p['status']['containerStatuses'])}
    require(len({x['pv'] for x in out.values()})==2,'PV non distincts')
    endpoints={}
    for sl in obj('-n',NS,'get','endpointslices','-l','kubernetes.io/service-name='+STS)['items']:
        require(owned(sl,'Service',uid(s)),'EndpointSlice hors Service')
        if sl['addressType']!='IPv4': continue
        for e in sl['endpoints']:
            if e.get('conditions',{}).get('ready') is not True or e.get('conditions',{}).get('terminating'): continue
            ref=e.get('targetRef',{}); n=ref.get('name'); require(n in out and ref.get('kind')=='Pod' and ref.get('uid')==out[n]['uid'] and e.get('hostname')==n and out[n]['ip'] in e['addresses'],'Endpoint inattendu'); endpoints[n]=out[n]['ip']
    require(endpoints=={n:p['ip'] for n,p in out.items()},'Endpoints incomplets')
    return {**ids,'generation':t['metadata']['generation'],'revision':status['currentRevision'],'pods':out}

def compare(old,new):
    require(all(old[x]==new[x] for x in ('ns','sts','svc','generation','revision')),'Contrôleur/Service changé')
    require(old['pods']['stockage-1']==new['pods']['stockage-1'],'Pod non ciblé changé')
    a,b=old['pods']['stockage-0'],new['pods']['stockage-0']
    require(a['uid']!=b['uid'] and all(a[x]==b[x] for x in ('node','claim_name','claim','pv_name','pv','affinity')),'Remplacement ou stockage non prouvé')

def wait_state(ids,old=None):
    deadline=time.monotonic()+150
    while True:
        try:
            s=state(ids)
            if old is not None: compare(old,s)
            return s
        except (RuntimeError,subprocess.CalledProcessError) as e:
            if time.monotonic()>=deadline: raise
            print('WAIT',e,flush=True); time.sleep(3)

def files(s,markers,write=False):
    for n in NAMES:
        command='set -e; test ! -e /data/marker.txt; printf "%s" "$1" > /data/marker.txt; cat /data/marker.txt' if write else 'cat /data/marker.txt'
        args=['-n',NS,'exec',n,'-c','test','--','sh','-ec',command,'sh',markers[n]]
        print('ACTION',shlex.join(['kubectl',*args]),flush=True); actual=k(*args); require(actual==markers[n],'Marqueur incorrect : '+n); show('FILE',{'pod':n,'marker':actual})
PROBE='''import json,socket,sys,urllib.request
host,ip=sys.argv[1:]; ips=sorted({x[4][0] for x in socket.getaddrinfo(host,8080,socket.AF_INET,socket.SOCK_STREAM)})
assert ips==[ip], (host,ips,ip)
u=urllib.request.build_opener(urllib.request.ProxyHandler({}))
with u.open('http://'+host+':8080/marker.txt',timeout=3) as r: print(json.dumps({'dns':ips,'http':r.status,'marker':r.read().decode()}))'''
def dns(s,markers):
    # Resolve each ordinal from the other Pod, not from its own /etc/hosts.
    for i,n in enumerate(NAMES):
        host=n+'.'+DOMAIN; result=json.loads(k('-n',NS,'exec',NAMES[1-i],'-c','test','--','python','-c',PROBE,host,s['pods'][n]['ip']))
        require(result=={'dns':[s['pods'][n]['ip']],'http':200,'marker':markers[n]},'DNS/HTTP/marker incorrect'); show('DNS_HTTP',{'source':NAMES[1-i],'host':host,**result})

def main():
    mode,ga,va,sa=sys.argv[1:]; git=private(ga,'gitops.'); vs=private(va,'volumes.'); ss=private(sa,'stateful.'); base_ok(git)
    if mode=='create':
        require(not list(ss.iterdir()),'Session non vide'); fresh(vs)
        for n in ('server-0','agent-0','agent-1'):
            rows=subprocess.check_output(['docker','exec','k3d-cloudshop-k8s-'+n,'ctr','-n','k8s.io','images','ls'],text=True,timeout=20).splitlines(); require(any(l.split() and l.split()[0]==IMAGE and 'linux/amd64' in l for l in rows),'Image absente '+n)
        require(input('Confirmer CREER STOCKAGE : ')=='CREER STOCKAGE','Annulé'); base_ok(git); fresh(vs)
        ns=obj('create','namespace',NS); save(ss/'namespace.json',{'ns':uid(ns)}); show('NAMESPACE_CREATED',{'ns':uid(ns)})
        # Multi-object create may be partial; record each response separately.
        import yaml
        for doc in yaml.safe_load_all((BASE/'stateful.yaml').read_text()):
            kind={'Service':'svc','StatefulSet':'sts'}[doc['kind']]; raw=subprocess.check_output(['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s','create','-f','-','-o','json'],input=json.dumps(doc),text=True,timeout=25); o=json.loads(raw); save(ss/(kind+'.json'),{kind:uid(o)}); show('CREATED',{'kind':kind,'uid':uid(o)})
        return
    ids={**load(ss/'namespace.json'),**load(ss/'svc.json'),**load(ss/'sts.json')}
    if mode=='bound':
        require(not (ss/'before.json').exists(),'Déjà relevé'); s=wait_state(ids); retained(vs,pairs(s)); require(state(ids)==s,'Etat changé'); save(ss/'before.json',s); show('STATEFUL_BEFORE',s); return
    old=load(ss/'before.json')
    if mode=='write':
        require(not (ss/'markers.json').exists(),'Ecriture déjà tentée'); require(state(ids)==old,'Etat changé'); retained(vs,pairs(old)); require(state(ids)==old,'Etat changé'); markers={n:'CLOUDSHOP-'+n+'-'+uuid.uuid4().hex for n in NAMES}; save(ss/'markers.json',markers); files(old,markers,True); dns(old,markers); require(state(ids)==old,'Etat changé'); save(ss/'written.json',True); return
    markers=load(ss/'markers.json'); require(load(ss/'written.json') is True,'Ecriture non prouvée')
    if mode=='replace':
        require(not (ss/'delete-attempt.json').exists(),'Suppression déjà tentée'); require(state(ids)==old,'Etat changé'); files(old,markers); retained(vs,pairs(old)); require(input('Confirmer SUPPRIMER stockage-0 : ')=='SUPPRIMER stockage-0','Annulé'); base_ok(git); require(state(ids)==old,'Cible changée'); save(ss/'delete-attempt.json',{'pod':'stockage-0','uid':old['pods']['stockage-0']['uid']}); print('ACTION kubectl delete pod stockage-0 -n cloudshop-storage --timeout=90s',flush=True); print(k('-n',NS,'delete','pod','stockage-0','--timeout=90s',timeout=100),flush=True); save(ss/'deleted.json',True); return
    require(load(ss/'deleted.json') is True,'Suppression non confirmée')
    require(mode=='final','Mode inconnu'); require(not (ss/'after.json').exists(),'Déjà vérifié'); s=wait_state(ids,old); files(s,markers); dns(s,markers); retained(vs,pairs(s)); base_ok(git); require(state(ids)==s,'Etat changé pendant lecture'); save(ss/'after.json',s); show('STATEFUL_AFTER',s); print('STATEFUL_IDENTITY_FILES_DNS_MATCH',flush=True)
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver preuves et objets ; aucune relance aveugle.',file=sys.stderr); sys.exit(1)
