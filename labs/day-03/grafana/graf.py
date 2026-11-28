"""J3-PM-04: separate Grafana; no modification to Prometheus or earlier objects."""
import base64,contextlib,hashlib,json,math,os,runpy,secrets,stat,subprocess,sys,time,urllib.request,urllib.parse
from pathlib import Path
import yaml
BASE=Path(__file__).resolve().parent
NS='cloudshop-metrics'; IMAGE='docker.io/grafana/grafana:12.4.16'; PORT=13000
PIN='b54f6a65998f60476fb3a6d833c39178422553cc'
UID='cloudshop-overview'; DS='cloudshop-prometheus'; URL='http://prometheus.cloudshop-metrics.svc.cluster.local:9090'
KINDS=[('ConfigMap','grafana-provisioning'),('Deployment','grafana'),('Service','grafana')]
EXPRS=('up','sum(rate(apiserver_request_total[1m]))','argocd_app_info{name="cloudshop-gitops"}')
def need(ok,msg):
    if not ok: raise RuntimeError(msg)
def documents():
    b=(BASE/'../observability/metrics.yaml').read_bytes()
    need(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==PIN,'Manifeste historique différent')
    docs=[d for d in yaml.safe_load_all(b) if (d['kind'],d['metadata']['name']) in KINDS]
    need([(d['kind'],d['metadata']['name']) for d in docs]==KINDS,'Sélection Grafana inattendue')
    docs[1]['spec']['template']['spec']['containers'][0]['imagePullPolicy']='Never'
    need(list(yaml.safe_load_all((BASE/'grafana.yaml').read_text()))==docs,'Manifeste Grafana différent')
    return docs
def subset(actual,wanted):
    if isinstance(wanted,dict): return isinstance(actual,dict) and all(k in actual and subset(actual[k],x) for k,x in wanted.items())
    if isinstance(wanted,list): return isinstance(actual,list) and len(actual)==len(wanted) and all(subset(a,b) for a,b in zip(actual,wanted))
    return actual==wanted
def dashboard(d,source):
    need(source['uid']==DS and source['type']=='prometheus' and source['access']=='proxy' and source['url']==URL,'Datasource incorrecte')
    need(d['uid']==UID and d['title']=='CloudShop — Kubernetes et GitOps','Dashboard inattendu')
    panels=d['panels']; need(len(panels)==3,'Nombre de panneaux inattendu')
    for i,(p,expr,typ) in enumerate(zip(panels,EXPRS,('timeseries','timeseries','stat')),1):
        need(p['id']==i and p['type']==typ and p['datasource']['uid']==DS and len(p['targets'])==1 and p['targets'][0]['expr']==expr,'Panneau ou requête inattendu')
def rate_status(rows):
    if not rows: return 'RATE_NOT_OBSERVED'
    need(len(rows)==1 and math.isfinite(float(rows[0]['value'][1])) and float(rows[0]['value'][1])>=0,'Débit invalide')
    return 'RATE_OBSERVED'
def state(v,gs,ms):
    k,obj,uid,name,owned,ready,load=(v[x] for x in ('k','obj','uid','name','owned','ready','load'))
    docs=documents(); ns=obj('get','ns',NS); need(uid(ns)==load(ms/'namespace.json'),'Namespace métriques différent')
    cm,dep,svc=[obj('-n',NS,'get',d['kind'],d['metadata']['name']) for d in docs]
    for d,o in zip(docs,(cm,dep,svc)):
        need(uid(o)==load(gs/(d['kind']+'.json')) and not o['metadata'].get('deletionTimestamp'),'Identité Grafana différente')
    secret_uid=k('-n',NS,'get','secret','grafana-lab-auth','-o','jsonpath={.metadata.uid}').strip()
    need(secret_uid==load(gs/'secret.json'),'Secret différent')
    need(cm['data']==docs[0]['data'],'Provisioning différent')
    spec=dep['spec']; st=dep['status']; expected=docs[1]['spec']
    need(spec['replicas']==1 and spec['selector']==expected['selector'] and st.get('observedGeneration',0)>=dep['metadata']['generation'] and all(st.get(x)==1 for x in ('replicas','readyReplicas','updatedReplicas','availableReplicas')),'Deployment Grafana non convergé')
    rs=[o for o in obj('-n',NS,'get','rs')['items'] if owned(o,'Deployment',uid(dep)) and o['spec'].get('replicas',0)>0]
    ps=[o for o in obj('-n',NS,'get','pods')['items'] if o['metadata'].get('labels',{}).get('app')=='grafana']
    need(len(rs)==len(ps)==1 and ready(ps[0]) and owned(ps[0],'ReplicaSet',uid(rs[0])),'Pod Grafana inattendu')
    p=ps[0]; pod=p['spec']; wanted=expected['template']['spec']
    for z in ('automountServiceAccountToken','securityContext','containers','volumes'): need(subset(pod.get(z),wanted[z]),'Configuration Pod différente : '+z)
    sv=svc['spec']; need(sv['type']=='ClusterIP' and sv['clusterIP']!='None' and sv['selector']=={'app':'grafana'} and not sv.get('externalIPs') and len(sv['ports'])==1 and sv['ports'][0]['port']==sv['ports'][0]['targetPort']==3000,'Service Grafana inattendu')
    ip=p['status']['podIP']; endpoints=[]
    for sl in obj('-n',NS,'get','endpointslices','-l','kubernetes.io/service-name=grafana')['items']:
        need(owned(sl,'Service',uid(svc)),'EndpointSlice hors service')
        for e in sl['endpoints']:
            if e.get('conditions',{}).get('ready') is True and not e.get('conditions',{}).get('terminating'):
                need(e.get('targetRef',{}).get('uid')==uid(p) and ip in e['addresses'],'Endpoint différent'); endpoints.append(ip)
    need(endpoints==[ip],'Endpoint non prêt')
    return {'namespace':uid(ns),'cm':uid(cm),'deployment':uid(dep),'service':uid(svc),'secret':secret_uid,'generation':dep['metadata']['generation'],'rs':uid(rs[0]),'pod':name(p),'pod_uid':uid(p),'node':pod['nodeName'],'ip':ip,'service_ip':sv['clusterIP'],'restarts':sum(c['restartCount'] for c in p['status']['containerStatuses'])}
def port_free():
    need(not subprocess.check_output(['ss','-lntH','sport = :'+str(PORT)],text=True,timeout=10).strip(),'Port local occupé')
@contextlib.contextmanager
def tunnel(gs):
    port_free()
    with (gs/'tunnel.log').open('a+',encoding='utf-8') as log:
        log.seek(0,2); start=log.tell()
        p=subprocess.Popen(['kubectl','--context','k3d-cloudshop-k8s','-n',NS,'port-forward','--address','127.0.0.1','svc/grafana',str(PORT)+':3000'],stdout=log,stderr=log)
        try:
            end=time.monotonic()+25
            while True:
                need(p.poll() is None,'Port-forward terminé')
                with (gs/'tunnel.log').open() as f:
                    f.seek(start); ok='Forwarding from 127.0.0.1:'+str(PORT)+' -> 3000' in f.read()
                if ok: break
                need(time.monotonic()<end,'Port-forward non prêt'); time.sleep(.5)
            yield
        finally:
            if p.poll() is None:
                p.terminate()
                try: p.wait(timeout=5)
                except subprocess.TimeoutExpired: p.kill(); p.wait()
    port_free()
def main():
    mode,ga,ma,gsa=sys.argv[1:]; v=runpy.run_path(str(BASE/'../volumes/volume.py')); db=runpy.run_path(str(BASE/'../postgresql/db.py')); prom=runpy.run_path(str(BASE/'../prometheus/prom.py'))
    k,obj,private,load,save,show,base_ok=(v[x] for x in ('k','obj','private','load','save','show','base_ok'))
    git=private(ga,'gitops.'); ms=private(ma,'metrics.'); gs=private(gsa,'grafana.'); base_ok(git); docs=documents()
    def fresh():
        for kind,n in [('secret','grafana-lab-auth'),('cm','grafana-provisioning'),('deploy','grafana'),('svc','grafana')]:
            need(not k('-n',NS,'get',kind,n,'--ignore-not-found','-o','name').strip(),'Collision '+kind)
        db['capacity'](); port_free()
        entries=[e for e in load(Path.home()/'cloudshop-lab/cache/versions.lock.json') if e['ref']==IMAGE]; need(len(entries)==1 and entries[0]['architecture']=='amd64','Lock image absent')
        h=json.loads(subprocess.check_output(['docker','image','inspect',IMAGE],text=True,timeout=20))[0]; need(h['Id']==entries[0]['id'] and h['Architecture']=='amd64','Image hôte différente')
        for n in ('server-0','agent-0','agent-1'):
            rows=subprocess.check_output(['docker','exec','k3d-cloudshop-k8s-'+n,'ctr','-n','k8s.io','images','ls'],text=True,timeout=20).splitlines(); need(any(x.split() and x.split()[0]==IMAGE and 'linux/amd64' in x for x in rows),'Image absente '+n)
    def create(d):
        cmd=['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s','create','-f','-','-o','jsonpath={.metadata.uid}']
        p=subprocess.run(cmd,input=json.dumps(d),text=True,capture_output=True,timeout=25); need(p.returncode==0 and p.stdout.strip(),'Création échouée '+d['kind']); return p.stdout.strip()
    if mode=='prepare':
        need(not list(gs.iterdir()),'Session non vide'); fresh(); save(gs/'prepared.json',True); print('GRAFANA_PREPARED'); return
    need(load(gs/'prepared.json') is True,'Préparation absente')
    if mode=='create':
        need(not (gs/'attempt.json').exists(),'Création déjà tentée'); fresh(); need(input('Confirmer CREER GRAFANA : ')=='CREER GRAFANA','Annulé'); base_ok(git); fresh(); save(gs/'attempt.json',True)
        password=secrets.token_hex(24)
        with os.fdopen(os.open(gs/'password',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w') as f: f.write(password)
        save(gs/'secret.json',create({'apiVersion':'v1','kind':'Secret','metadata':{'name':'grafana-lab-auth','namespace':NS},'type':'Opaque','stringData':{'password':password}}))
        for d in docs:
            u=create(d); save(gs/(d['kind']+'.json'),u); show('CREATED',{'kind':d['kind'],'uid':u})
        print('GRAFANA_CREATED'); return
    if mode=='ready':
        need(not (gs/'ready.json').exists(),'Déjà relevé'); end=time.monotonic()+180
        while True:
            try: s=state(v,gs,ms); break
            except (RuntimeError,subprocess.CalledProcessError,subprocess.TimeoutExpired,KeyError,ValueError):
                if time.monotonic()>=end: raise
                time.sleep(3)
        base_ok(git); save(gs/'ready.json',s); show('GRAFANA_READY',s); return
    s=load(gs/'ready.json'); need(state(v,gs,ms)==s,'Etat Grafana changé')
    def api():
        file=gs/'password'; st=file.stat(); need(not file.is_symlink() and stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o600,'Fichier auth non privé')
        auth='Basic '+base64.b64encode(('admin:'+file.read_text()).encode()).decode()
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def get(path):
            with opener.open(urllib.request.Request('http://127.0.0.1:'+str(PORT)+path,headers={'Authorization':auth}),timeout=8) as r: return json.load(r)
        with tunnel(gs):
            need(get('/api/health')['database']=='ok','Base Grafana non prête')
            d=get('/api/dashboards/uid/'+UID)['dashboard']; source=get('/api/datasources/uid/'+DS); dashboard(d,source)
            def query(expr):
                path='/api/datasources/proxy/uid/'+DS+'/api/v1/query?'+urllib.parse.urlencode({'query':expr})
                return prom['vector'](get(path))
            up=query(EXPRS[0]); prom['check_up'](up); argo=query(EXPRS[2]); total=query('sum(apiserver_request_total)'); prom['check_samples'](total,argo)
            rate=query(EXPRS[1]); verdict=rate_status(rate)
        return {'dashboard':UID,'panels':[{'id':p['id'],'type':p['type'],'expr':p['targets'][0]['expr']} for p in d['panels']],'up':up,'api_total':total,'argo':argo,'rate':rate,'rate_status':verdict}
    if mode=='api':
        need(not (gs/'api.json').exists(),'Déjà relevé'); evidence=api(); need(state(v,gs,ms)==s,'Etat changé'); save(gs/'api.json',evidence); show('GRAFANA_API_EVIDENCE',evidence); return
    need((gs/'api.json').exists(),'Preuve API absente')
    if mode=='view':
        need(not (gs/'view.json').exists(),'Observation déjà consignée')
        with tunnel(gs):
            print('Ouvrir http://127.0.0.1:13000/d/cloudshop-overview dans le navigateur de la VM (ou tunnel SSH privé déjà validé).',flush=True)
            print('Login admin ; mot de passe dans GSESSION/password, consulter uniquement hors partage écran. Fermer session navigateur avant de terminer.',flush=True)
            result=input('Après lecture, saisir VU (3 panneaux affichés avec données), PARTIEL ou NON OBSERVE : ')
            need(result in ('VU','PARTIEL','NON OBSERVE'),'Observation non valide')
        need(state(v,gs,ms)==s,'Etat changé'); save(gs/'view.json',{'declaration':result,'time_unix':time.time()}); print('BROWSER_DECLARED_'+result); return
    need(mode=='final','Mode inconnu'); port_free(); previous=load(gs/'api.json'); evidence=api(); need(state(v,gs,ms)==s,'Etat changé'); base_ok(git); db['capacity'](); show('GRAFANA_API_FINAL',evidence)
    view=load(gs/'view.json') if (gs/'view.json').exists() else {'declaration':'NON OBSERVE'}
    show('BROWSER_DECLARATION',view); print('J3_PM04_RETAINED — API_MATCH, navigateur '+view['declaration']+' (déclaration, capture à vérifier)')
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt):
        print('STOP: étape non conforme ; conserver les objets et la session, diagnostic ciblé hors partage. Aucun secret ni relance automatique.',file=sys.stderr); sys.exit(1)
