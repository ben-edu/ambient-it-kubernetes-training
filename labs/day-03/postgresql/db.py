"""J3-AM-04 classroom lab; no cleanup, no promotion, no secret output."""
import hashlib,ipaddress,json,runpy,secrets,shutil,subprocess,sys,time,uuid
from pathlib import Path
import yaml
BASE=Path(__file__).resolve().parent
S=runpy.run_path(str(BASE/'../stateful/stateful.py'))
require,k,obj,uid,name,owned,private,save,load,show,base_ok,ready=(S[x] for x in ('require','k','obj','uid','name','owned','private','save','load','show','base_ok','ready'))
NS='cloudshop-db'; IMAGE='docker.io/library/postgres:17.12-bookworm'; HOST='pg-primary.cloudshop-db.svc.cluster.local'
ROLES=('primary','standby'); NODE={r:'k3d-cloudshop-k8s-agent-'+str(i) for i,r in enumerate(ROLES)}
PINS={'primary':'5c4eae41be6c9b2a75618cadbd445da1066cdf99','standby':'6c01e8576290829ee62c6dab07b0ba57c152b5eb'}
def documents(role,cidr):
    b=(BASE/('../kubernetes/postgres-'+role+'.yaml')).read_bytes()
    require(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==PINS[role],'Manifest historique modifié')
    docs=list(yaml.safe_load_all(b))
    for d in docs:
        if d['kind']=='StatefulSet':
            spec=d['spec']; spec['persistentVolumeClaimRetentionPolicy']={'whenDeleted':'Retain','whenScaled':'Retain'}
            pod=spec['template']['spec']; pod['automountServiceAccountToken']=False
            if role=='primary':
                env=next(e for e in pod['containers'][0]['env'] if e['name']=='STANDBY_CIDR'); env['value']=cidr
    return docs

def capacity():
    mem=int(next(l.split()[1] for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:')))*1024
    dockerroot=subprocess.check_output(['docker','info','--format','{{.DockerRootDir}}'],text=True,timeout=20).strip()
    paths=['/',dockerroot]; free=[shutil.disk_usage(p).free for p in paths]; show('HOST_CAPACITY',{'mem_available_bytes':mem,'free_bytes':dict(zip(paths,free))})
    require(mem>=2*1024**3 and min(free)>=8*1024**3,'Marge hôte insuffisante (seuil provisoire)')
def network():
    nets={r:ipaddress.IPv4Network(obj('get','node',NODE[r])['spec']['podCIDR']) for r in ROLES}
    require(not nets['primary'].overlaps(nets['standby']),'PodCIDR superposés'); return str(nets['standby'])
def cache():
    lock=load(Path.home()/'cloudshop-lab/cache/versions.lock.json'); entries=[e for e in lock if e['ref'] in ('postgres:17.12-bookworm',IMAGE)]
    require(len(entries)==1 and entries[0]['architecture']=='amd64','Lock image absent')
    h=json.loads(subprocess.check_output(['docker','image','inspect',IMAGE],text=True,timeout=20))[0]
    require(h['Id']==entries[0]['id'] and h['Architecture']=='amd64','Image hôte différente du lock')
    for n in ('server-0','agent-0','agent-1'):
        rows=subprocess.check_output(['docker','exec','k3d-cloudshop-k8s-'+n,'ctr','-n','k8s.io','images','ls'],text=True,timeout=20).splitlines()
        require(any(l.split() and l.split()[0]==IMAGE and 'linux/amd64' in l for l in rows),'Image absente '+n)
def previous(vs,ss,extra=()):
    ids={**load(ss/'namespace.json'),**load(ss/'svc.json'),**load(ss/'sts.json')}; before=load(ss/'before.json'); after=load(ss/'after.json'); S['compare'](before,after)
    require(load(ss/'written.json') is True and load(ss/'deleted.json') is True and S['state'](ids)==after,'StatefulSet précédent modifié')
    markers=load(ss/'markers.json'); S['files'](after,markers); S['retained'](vs,[*S['pairs'](after),*extra]); require(S['state'](ids)==after,'Etat précédent changé')
def fresh(vs,ss):
    previous(vs,ss); require(not k('get','ns',NS,'--ignore-not-found','-o','name').strip(),'Namespace DB présent')
    sc=obj('get','storageclass','local-path'); require(sc['provisioner']=='rancher.io/local-path' and sc['volumeBindingMode']=='WaitForFirstConsumer' and sc['reclaimPolicy']=='Delete','StorageClass différente')
    d=obj('-n','kube-system','get','deploy','local-path-provisioner'); require(d['status'].get('observedGeneration',0)>=d['metadata']['generation'] and d['spec']['replicas']==1 and d['status'].get('readyReplicas')==1,'Provisioner non prêt')
    capacity(); cache(); return network()
def create(doc,secret=False):
    cmd=['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s','create','-f','-','-o','jsonpath={.metadata.uid}']
    p=subprocess.run(cmd,input=json.dumps(doc),text=True,capture_output=True,timeout=25)
    require(p.returncode==0 and bool(p.stdout.strip()),'Création échouée : '+doc['kind']+'/'+doc['metadata']['name']); return p.stdout.strip()
def create_role(role,cidr,ds):
    for doc in documents(role,cidr):
        n=doc['metadata']['name']; u=create(doc); save(ds/(doc['kind']+'-'+n+'.json'),u); show('CREATED',{'kind':doc['kind'],'name':n,'uid':u})
def identity(role,ds):
    n='pg-'+role; p=n+'-0'; c='data-'+p
    t=obj('-n',NS,'get','sts',n); sv=obj('-n',NS,'get','svc',n); pod=obj('-n',NS,'get','pod',p); claim=obj('-n',NS,'get','pvc',c)
    require(uid(t)==load(ds/('StatefulSet-'+n+'.json')) and uid(sv)==load(ds/('Service-'+n+'.json')) and not any(o['metadata'].get('deletionTimestamp') for o in (t,sv,pod,claim)),'Identités DB inattendues')
    st=t['status']; require(t['spec']['replicas']==1 and t['spec']['serviceName']==n and st.get('observedGeneration',0)>=t['metadata']['generation'] and all(st.get(x)==1 for x in ('replicas','readyReplicas','currentReplicas','updatedReplicas')) and st.get('currentRevision')==st.get('updateRevision'),'StatefulSet non convergé')
    spec=pod['spec']; require(ready(pod) and owned(pod,'StatefulSet',uid(t)) and spec['nodeName']==NODE[role] and spec.get('automountServiceAccountToken') is False and len(spec['containers'])==1 and spec['containers'][0]['name']=='postgres' and spec['containers'][0]['image']==IMAGE and spec['containers'][0]['imagePullPolicy']=='Never','Pod DB inattendu')
    require(sv['spec']['clusterIP']=='None' and sv['spec']['type']=='ClusterIP' and sv['spec']['selector']=={'app':'postgres','role':role} and not sv['spec'].get('externalIPs') and len(sv['spec']['ports'])==1 and sv['spec']['ports'][0]['port']==sv['spec']['ports'][0]['targetPort']==5432,'Service DB inattendu')
    q=claim['spec']; require(claim['status']['phase']=='Bound' and q['storageClassName']=='local-path' and q['accessModes']==['ReadWriteOnce'] and q['resources']['requests']['storage']=='2Gi' and any(v['name']=='data' and v.get('persistentVolumeClaim',{}).get('claimName')==c for v in spec['volumes']),'Claim DB inattendu')
    pv=obj('get','pv',q['volumeName']); z=pv['spec']; ref=z['claimRef']; require(pv['status']['phase']=='Bound' and not pv['metadata'].get('deletionTimestamp') and (ref['namespace'],ref['name'],ref['uid'])==(NS,c,uid(claim)) and z['storageClassName']=='local-path' and z['accessModes']==['ReadWriteOnce'] and z['capacity']['storage']=='2Gi' and z['persistentVolumeReclaimPolicy']=='Delete' and bool(z.get('local') or z.get('hostPath')) and bool(z.get('nodeAffinity',{}).get('required')),'PV DB inattendu')
    ip=pod['status']['podIP']; endpoints=[]
    for sl in obj('-n',NS,'get','endpointslices','-l','kubernetes.io/service-name='+n)['items']:
        require(owned(sl,'Service',uid(sv)),'EndpointSlice hors service')
        for e in sl['endpoints']:
            if e.get('conditions',{}).get('ready') is True and not e.get('conditions',{}).get('terminating'):
                require(e.get('targetRef',{}).get('uid')==uid(pod) and ip in e['addresses'],'Endpoint inattendu'); endpoints.append(ip)
    require(endpoints==[ip],'Endpoint DB non prêt')
    return {'sts':uid(t),'svc':uid(sv),'generation':t['metadata']['generation'],'revision':st['currentRevision'],'pod':uid(pod),'ip':ip,'node':spec['nodeName'],'claim_name':c,'claim':uid(claim),'pv_name':name(pv),'pv':uid(pv),'affinity':z['nodeAffinity'],'restarts':sum(x['restartCount'] for x in pod['status']['containerStatuses'])}
def dbstate(ds,roles):
    require(uid(obj('get','ns',NS))==load(ds/'namespace.json'),'Namespace DB changé')
    require(uid(obj('-n',NS,'get','cm','pg-primary-init'))==load(ds/'ConfigMap-pg-primary-init.json'),'ConfigMap changé')
    # Read only metadata, never emit Secret data.
    require(k('-n',NS,'get','secret','pg-lab-auth','-o','jsonpath={.metadata.uid}').strip()==load(ds/'secret.json'),'Secret changé')
    names={'pg-'+r for r in roles}; require(all({name(x) for x in obj('-n',NS,'get',typ)['items']}==expected for typ,expected in [('sts',names),('svc',names),('pods',{n+'-0' for n in names}),('pvc',{'data-'+n+'-0' for n in names})]),'Inventaire DB inattendu')
    out={r:identity(r,ds) for r in roles}; require(len({x['pv'] for x in out.values()})==len(roles),'PV DB non distincts'); return out

def pairs(s): return [(NS,x['claim_name'],x['claim'],x['pv_name'],x['pv']) for x in s.values()]
def sql(role,query):
    args=['-n',NS,'exec','pg-'+role+'-0','-c','postgres','--','psql','-X','-w','-U','postgres','-d','cloudshop','-v','ON_ERROR_STOP=1','-Atc',query]
    p=subprocess.run(['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s',*args],text=True,capture_output=True,timeout=25)
    require(p.returncode==0,'SQL échoué sur '+role); return p.stdout.strip()
def poll(fn,seconds):
    deadline=time.monotonic()+seconds
    while True:
        try: return fn()
        except (RuntimeError,subprocess.CalledProcessError,KeyError) as e:
            if time.monotonic()>=deadline: raise
            print('WAIT',flush=True); time.sleep(2)
def primary_check():
    require(sql('primary','SHOW server_version_num')=='170012' and sql('primary','SELECT pg_is_in_recovery()')=='f' and sql('primary','SHOW wal_level')=='replica','Primary non conforme')
    require(sql('primary',"SELECT rolcanlogin AND rolreplication FROM pg_roles WHERE rolname='replicator'")=='t','Rôle replication absent')
    require(sql('primary',"SELECT count(*) FROM pg_hba_file_rules WHERE 'replicator'=ANY(user_name) AND 'replication'=ANY(database) AND auth_method='scram-sha-256' AND error IS NULL")=='1','Règle replication absente')
def stream(s):
    primary_check(); require(sql('standby','SHOW server_version_num')=='170012' and sql('standby','SELECT pg_is_in_recovery()')=='t' and sql('standby','SHOW transaction_read_only')=='on','Standby non conforme')
    sender=sql('primary',"SELECT application_name||'|'||host(client_addr)||'|'||state||'|'||sync_state FROM pg_stat_replication")
    receiver=sql('standby',"SELECT status||'|'||sender_host||'|'||sender_port FROM pg_stat_wal_receiver")
    require(sender=='cloudshop-standby|'+s['standby']['ip']+'|streaming|async' and receiver=='streaming|'+HOST+'|5432','Streaming non conforme')
    show('WAL_SENDER',sender); show('WAL_RECEIVER',receiver)
def marker_read(role,marker):
    return sql(role,"SELECT marker FROM public.replication_probe WHERE marker='"+marker+"'")
def validate_marker(marker):
    require(marker.startswith('CLOUDSHOP-') and len(marker)==42 and all(c in '0123456789abcdef' for c in marker[10:]),'Marqueur invalide')
def main():
    mode,ga,va,sa,da=sys.argv[1:]; git=private(ga,'gitops.'); vs=private(va,'volumes.'); ss=private(sa,'stateful.'); ds=private(da,'postgres.'); base_ok(git)
    if mode=='prepare':
        require(not list(ds.iterdir()),'Session non vide'); cidr=fresh(vs,ss); documents('primary',cidr); documents('standby',cidr); save(ds/'preflight.json',cidr); show('DB_PREFLIGHT',cidr); return
    cidr=load(ds/'preflight.json'); require(network()==cidr,'PodCIDR changé')
    if mode=='primary':
        require(not (ds/'namespace.json').exists(),'Création déjà tentée'); require(fresh(vs,ss)==cidr,'Préconditions changées'); require(input('Confirmer CREER PRIMARY : ')=='CREER PRIMARY','Annulé'); base_ok(git); require(fresh(vs,ss)==cidr,'Préconditions changées')
        save(ds/'create-attempt.json',True); save(ds/'namespace.json',uid(obj('create','namespace',NS)))
        secret={'apiVersion':'v1','kind':'Secret','metadata':{'name':'pg-lab-auth','namespace':NS},'type':'Opaque','stringData':{'admin-password':secrets.token_hex(24),'replication-password':secrets.token_hex(24)}}
        save(ds/'secret.json',create(secret,True)); create_role('primary',cidr,ds); return
    if mode=='primary-ready':
        require(not (ds/'primary.json').exists(),'Déjà relevé'); p=poll(lambda:dbstate(ds,('primary',)),180); poll(primary_check,60); previous(vs,ss,pairs(p)); require(dbstate(ds,('primary',))==p,'Primary changé'); save(ds/'primary.json',p); show('PRIMARY_READY',p); return
    primary=load(ds/'primary.json')
    if mode=='standby':
        require(not (ds/'standby-attempt.json').exists(),'Création déjà tentée'); require(dbstate(ds,('primary',))==primary,'Primary changé'); primary_check(); previous(vs,ss,pairs(primary)); capacity(); require(input('Confirmer CREER STANDBY : ')=='CREER STANDBY','Annulé'); base_ok(git); require(dbstate(ds,('primary',))==primary,'Primary changé'); save(ds/'standby-attempt.json',True); create_role('standby',cidr,ds); return
    if mode=='streaming':
        require(not (ds/'streaming.json').exists(),'Déjà relevé'); s=poll(lambda:dbstate(ds,ROLES),240); require(s['primary']==primary['primary'],'Primary changé'); poll(lambda:stream(s),60); previous(vs,ss,pairs(s)); require(dbstate(ds,ROLES)==s,'Etat DB changé'); save(ds/'streaming.json',s); show('DB_STREAMING',s); return
    s=load(ds/'streaming.json'); require(dbstate(ds,ROLES)==s,'Etat DB changé'); stream(s)
    if mode=='write':
        require(not (ds/'marker.json').exists(),'Ecriture déjà tentée'); require(sql('primary',"SELECT to_regclass('public.replication_probe') IS NULL")=='t','Table déjà présente'); previous(vs,ss,pairs(s)); require(input('Confirmer ECRIRE PRIMARY : ')=='ECRIRE PRIMARY','Annulé'); base_ok(git); require(dbstate(ds,ROLES)==s,'Etat DB changé'); stream(s); marker='CLOUDSHOP-'+uuid.uuid4().hex; validate_marker(marker); save(ds/'marker.json',marker)
        q="BEGIN; CREATE TABLE public.replication_probe (marker text PRIMARY KEY); INSERT INTO public.replication_probe VALUES ('"+marker+"'); COMMIT;"; print('SQL PRIMARY',q,flush=True); sql('primary',q); require(marker_read('primary',marker)==marker,'Ecriture non prouvée'); save(ds/'written.json',True); show('PRIMARY_MARKER',marker); return
    marker=load(ds/'marker.json'); validate_marker(marker); require(load(ds/'written.json') is True,'Ecriture non prouvée')
    def data():
        require(marker_read('primary',marker)==marker and marker_read('standby',marker)==marker,'Marqueur non retrouvé'); return marker
    if mode=='read':
        require(not (ds/'read.json').exists(),'Déjà relevé'); print('SQL STANDBY SELECT marker FROM public.replication_probe WHERE marker=\''+marker+'\';',flush=True); poll(data,60); stream(s); require(dbstate(ds,ROLES)==s,'Etat DB changé'); save(ds/'read.json',marker); show('STANDBY_MARKER',marker); print('REPLICATION_DATA_MATCH',flush=True); return
    require(load(ds/'read.json')==marker,'Lecture non prouvée')
    if mode=='inspect':
        data(); show('ROLES',{'primary_recovery':sql('primary','SELECT pg_is_in_recovery()'),'standby_recovery':sql('standby','SELECT pg_is_in_recovery()'),'standby_read_only':sql('standby','SHOW transaction_read_only')}); return
    require(mode=='final','Mode inconnu'); data(); previous(vs,ss,pairs(s)); base_ok(git); require(dbstate(ds,ROLES)==s,'Etat DB changé'); stream(s); capacity(); show('DB_RETAINED',s); print('J3_AM04_REPLICATION_MATCH',flush=True)
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt):
        # Do not expose subprocess stderr, input or exception payload potentially containing credentials.
        print('STOP: étape non conforme ; conserver les objets et la session, diagnostic ciblé avec le formateur. Aucun secret ni relance automatique.',file=sys.stderr); sys.exit(1)
