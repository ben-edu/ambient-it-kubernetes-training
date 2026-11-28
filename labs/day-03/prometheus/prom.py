"""J3-PM-02: isolated classroom VM, Prometheus only, no automatic repair."""
import hashlib,json,math,runpy,subprocess,sys,time
import os as env_os
from pathlib import Path
import yaml
BASE=Path(__file__).resolve().parent
NS='cloudshop-metrics'; IMAGE='docker.io/prom/prometheus:v3.13.5'
PIN='b54f6a65998f60476fb3a6d833c39178422553cc'
JOBS={'prometheus':'127.0.0.1:9090','kubernetes-api':'kubernetes.default.svc:443','argocd':'argocd-metrics.argocd.svc.cluster.local:8082'}
EXPRS=('up','sum(apiserver_request_total)','argocd_app_info{name="cloudshop-gitops"}','sum(rate(apiserver_request_total[1m]))')
KINDS=[('ServiceAccount','cloudshop-prometheus'),('ClusterRole','cloudshop-prometheus-metrics'),('ClusterRoleBinding','cloudshop-prometheus-metrics'),('ConfigMap','prometheus-config'),('Deployment','prometheus'),('Service','prometheus')]
QUERY="""import json,sys,urllib.request,urllib.parse
base='http://prometheus.cloudshop-metrics.svc.cluster.local:9090'
u=urllib.request.build_opener(urllib.request.ProxyHandler({}))
path='/api/v1/query?'+urllib.parse.urlencode({'query':sys.argv[1]})
with u.open(base+path,timeout=8) as r: print(json.dumps(json.load(r)))"""
def need(ok,msg):
    if not ok: raise RuntimeError(msg)
def documents():
    b=(BASE/'../observability/metrics.yaml').read_bytes()
    need(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==PIN,'Manifeste historique différent')
    ds=[d for d in yaml.safe_load_all(b) if (d['kind'],d['metadata']['name']) in KINDS]
    need([(d['kind'],d['metadata']['name']) for d in ds]==KINDS,'Sélection inattendue')
    ds[4]['spec']['template']['spec']['containers'][0]['imagePullPolicy']='Never'
    need(list(yaml.safe_load_all((BASE/'prometheus.yaml').read_text()))==ds,'Manifest Prometheus différent de la sélection historique')
    return ds

def vector(data):
    need(data['status']=='success' and data['data']['resultType']=='vector','Réponse PromQL non vectorielle')
    rows=data['data']['result']; need(isinstance(rows,list),'Résultat inattendu')
    for r in rows:
        need(len(r['value'])==2 and all(math.isfinite(float(x)) for x in r['value']),'Échantillon non fini')
    return rows

def check_up(rows):
    found={}
    for r in rows:
        m=r['metric']; job=m['job']; need(job in JOBS and job not in found and m['instance']==JOBS[job],'Job ou instance inattendu')
        found[job]=float(r['value'][1])
    need(found=={j:1.0 for j in JOBS},'Trois cibles UP non prouvées'); return found

def check_samples(api,argo):
    need(len(api)==1 and float(api[0]['value'][1])>0,'Compteur API absent/non positif')
    need(len(argo)==1,'Application Argo absente ou ambiguë')
    r=argo[0]; m=r['metric']; need(m.get('name')=='cloudshop-gitops' and m.get('job')=='argocd' and m.get('instance')==JOBS['argocd'] and m.get('sync_status')=='Synced' and m.get('health_status')=='Healthy' and float(r['value'][1])==1,'Métrique Argo non conforme')

def os_env_grafana():
    return env_os.environ.get('GRAFANA_INCLUDED')=='1'

def main():
    mode,ga,ma=sys.argv[1:]; v=runpy.run_path(str(BASE/'../volumes/volume.py')); db=runpy.run_path(str(BASE/'../postgresql/db.py'))
    k,obj,uid,name,owned,ready,private,load,save,show,base_ok=(v[x] for x in ('k','obj','uid','name','owned','ready','private','load','save','show','base_ok'))
    git=private(ga,'gitops.'); ms=private(ma,'metrics.'); base_ok(git); docs=documents()
    def cache():
        entries=[e for e in load(Path.home()/'cloudshop-lab/cache/versions.lock.json') if e['ref']==IMAGE]; need(len(entries)==1 and entries[0]['architecture']=='amd64','Lock image absent')
        h=json.loads(subprocess.check_output(['docker','image','inspect',IMAGE],text=True,timeout=20))[0]; need(h['Id']==entries[0]['id'] and h['Architecture']=='amd64','Image hôte différente')
        for n in ('server-0','agent-0','agent-1'):
            rows=subprocess.check_output(['docker','exec','k3d-cloudshop-k8s-'+n,'ctr','-n','k8s.io','images','ls'],text=True,timeout=20).splitlines(); need(any(x.split() and x.split()[0]==IMAGE and 'linux/amd64' in x for x in rows),'Image absente '+n)
    def fresh():
        for kind,n in [('ns',NS),('clusterrole',KINDS[1][1]),('clusterrolebinding',KINDS[2][1])]: need(not k('get',kind,n,'--ignore-not-found','-o','name').strip(),'Collision '+kind+'/'+n)
        db['capacity'](); mem=int(next(l.split()[1] for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:'))); need(mem>=3*1024**2,'Marge RAM provisoire 3GiB insuffisante'); cache()
    def key(d): return d['kind']+'-'+d['metadata']['name']
    def get(d): return obj(*(['-n',NS] if d['metadata'].get('namespace') else []),'get',d['kind'],d['metadata']['name'])
    def state():
        extra=None
        if os_env_grafana():
            need(mode=='final','Extension Grafana réservée au contrôle final')
            g=runpy.run_path(str(BASE/'../grafana/graf.py')); gs=private(env_os.environ['GSESSION'],'grafana.')
            extra=g['state'](v,gs,ms); need(extra==load(gs/'ready.json'),'Etat Grafana changé')
        ns=obj('get','ns',NS); need(uid(ns)==load(ms/'namespace.json') and not ns['metadata'].get('deletionTimestamp'),'Namespace différent')
        os=[get(d) for d in docs]
        for d,o in zip(docs,os): need(uid(o)==load(ms/(key(d)+'.json')) and not o['metadata'].get('deletionTimestamp'),'Identité différente '+key(d))
        sa,role,rb,cm,dep,svc=os; need(role['rules']==docs[1]['rules'] and rb['roleRef']==docs[2]['roleRef'] and rb['subjects']==docs[2]['subjects'] and cm['data']==docs[3]['data'],'RBAC/ConfigMap différent')
        s=dep['spec']; st=dep['status']; need(s['replicas']==1 and s['selector']==docs[4]['spec']['selector'] and st.get('observedGeneration',0)>=dep['metadata']['generation'] and all(st.get(z)==1 for z in ('replicas','readyReplicas','updatedReplicas','availableReplicas')),'Deployment non convergé')
        allpods=obj('-n',NS,'get','pods')['items']; need(len(allpods)==(2 if extra else 1),'Inventaire Pods inattendu'); ps=[o for o in allpods if not extra or uid(o)!=extra['pod_uid']]; rs=[r for r in obj('-n',NS,'get','rs')['items'] if owned(r,'Deployment',uid(dep)) and r['spec'].get('replicas',0)>0]; need(len(ps)==len(rs)==1 and ready(ps[0]) and owned(ps[0],'ReplicaSet',uid(rs[0])),'Pod/ReplicaSet inattendu'); p=ps[0]; spec=p['spec']; c=spec['containers']; expected=docs[4]['spec']['template']['spec']; need(spec['serviceAccountName']==name(sa) and len(c)==1 and all(c[0].get(z)==expected['containers'][0][z] for z in ('name','image','imagePullPolicy','args','resources')),'Conteneur inattendu'); need(any(x['name']=='data' and x.get('emptyDir',{}).get('sizeLimit')=='1Gi' for x in spec['volumes']),'Stockage inattendu')
        sv=svc['spec']; need(sv['type']=='ClusterIP' and sv['clusterIP']!='None' and sv['selector']=={'app':'prometheus'} and not sv.get('externalIPs') and len(sv['ports'])==1 and sv['ports'][0]['port']==sv['ports'][0]['targetPort']==9090,'Service inattendu')
        ip=p['status']['podIP']; endpoints=[]
        for sl in obj('-n',NS,'get','endpointslices','-l','kubernetes.io/service-name=prometheus')['items']:
            need(owned(sl,'Service',uid(svc)),'EndpointSlice hors service')
            for e in sl['endpoints']:
                if e.get('conditions',{}).get('ready') is True and not e.get('conditions',{}).get('terminating'): need(e.get('targetRef',{}).get('uid')==uid(p) and ip in e['addresses'],'Endpoint inattendu'); endpoints.append(ip)
        need(endpoints==[ip],'Endpoint non prêt'); need(all({o.split('/',1)[1] for o in k('-n',NS,'get',typ,'-o','name').splitlines()}==want for typ,want in [('deploy',{'prometheus'}|({'grafana'} if extra else set())),('svc',{'prometheus'}|({'grafana'} if extra else set())),('cm',{'prometheus-config','kube-root-ca.crt'}|({'grafana-provisioning'} if extra else set())),('pvc',set()),('secret',{'grafana-lab-auth'} if extra else set())]),'Inventaire métriques inattendu')
        return {'namespace':uid(ns),'objects':{key(d):uid(o) for d,o in zip(docs,os)},'generation':dep['metadata']['generation'],'rs':uid(rs[0]),'pod':name(p),'pod_uid':uid(p),'node':spec['nodeName'],'ip':ip,'service_ip':sv['clusterIP'],'restarts':sum(c['restartCount'] for c in p['status']['containerStatuses'])}
    def query(expr):
        need(expr in EXPRS,'Requête non autorisée'); ps=obj('-n','cloudshop','get','pods','-l','app=catalogue')['items']; need(len(ps)==1 and ready(ps[0]),'Catalogue non prêt'); return vector(json.loads(k('-n','cloudshop','exec',name(ps[0]),'-c','catalogue','--','python','-c',QUERY,expr)))
    def poll(fn,seconds):
        end=time.monotonic()+seconds
        while True:
            try: return fn()
            except (RuntimeError,subprocess.CalledProcessError,subprocess.TimeoutExpired,KeyError,ValueError) as e:
                if time.monotonic()>=end: raise
                print('WAIT',flush=True); time.sleep(3)
    if mode=='prepare':
        need(not list(ms.iterdir()),'Session non vide'); fresh(); save(ms/'prepared.json',True); print('PROM_PREPARED'); return
    need(load(ms/'prepared.json') is True,'Préparation absente')
    if mode=='create':
        need(not (ms/'attempt.json').exists(),'Création déjà tentée'); fresh(); need(input('Confirmer CREER PROMETHEUS : ')=='CREER PROMETHEUS','Annulé'); base_ok(git); fresh(); save(ms/'attempt.json',True); save(ms/'namespace.json',uid(obj('create','namespace',NS)))
        for d in docs:
            cmd=['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s','create','-f','-','-o','jsonpath={.metadata.uid}']; p=subprocess.run(cmd,input=json.dumps(d),text=True,capture_output=True,timeout=25); need(p.returncode==0 and p.stdout.strip(),'Création échouée '+key(d)); save(ms/(key(d)+'.json'),p.stdout.strip()); show('CREATED',{'object':key(d),'uid':p.stdout.strip()})
        return
    if mode=='ready':
        need(not (ms/'ready.json').exists(),'Déjà relevé'); s=poll(state,180); base_ok(git); save(ms/'ready.json',s); show('PROM_READY',s); return
    s=load(ms/'ready.json'); need(state()==s,'Etat Prometheus changé')
    def up():
        rows=query(EXPRS[0]); check_up(rows); return rows
    if mode=='targets':
        need(not (ms/'targets.json').exists(),'Déjà relevé'); rows=poll(up,90); need(state()==s,'Etat changé'); save(ms/'targets.json',rows); show('UP_SAMPLES',rows); return
    check_up(load(ms/'targets.json'))
    def samples():
        api=query(EXPRS[1]); argo=query(EXPRS[2]); check_samples(api,argo); return {'api':api,'argo':argo}
    if mode=='samples':
        need(not (ms/'samples.json').exists(),'Déjà relevé'); result=poll(samples,60); show('API_REQUESTS_TOTAL',result['api']); show('ARGO_APP_METRIC',result['argo']); rate=query(EXPRS[3]); show('API_RATE_1M',rate); result['rate']=rate; need(state()==s,'Etat changé'); save(ms/'samples.json',result); return
    need(mode=='final','Mode inconnu'); old=load(ms/'samples.json'); check_samples(old['api'],old['argo']); show('UP_SAMPLES_FINAL',up()); show('METRICS_FINAL',samples()); need(state()==s,'Etat changé'); base_ok(git); db['capacity'](); print('J3_PM02_METRICS_MATCH',flush=True)
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver objets et preuves ; aucune relance aveugle.',file=sys.stderr); sys.exit(1)
