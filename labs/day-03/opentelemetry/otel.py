"""J3-PM-03: isolated lab, pinned operator and bounded synthetic client trace."""
import hashlib,json,re,runpy,secrets,subprocess,sys,time
from pathlib import Path
import yaml
BASE=Path(__file__).resolve().parent
CACHE=Path.home()/'cloudshop-lab/cache'
PINS={'cert-manager-v1.21.3.yaml':'c04a51295adda2b1a775146751f973e787190778c7f35180861d9678876e5c74','opentelemetry-operator-v0.162.0.yaml':'f3c325ea93b72f696b1682aba460b2c7bb9f8ea601b5510073c62dcb824669bb'}
CN='cert-manager'; ON='opentelemetry-operator-system'; NS='cloudshop-tracing'; CR='cloudshop-traces'; DEP=CR+'-collector'
IMAGE='ghcr.io/open-telemetry/opentelemetry-collector-releases/opentelemetry-collector:0.162.0'
ROOT='cloudshop-lab-transaction'; CHILD='cloudshop-lab-http-health'
PROBE="""import json,sys,time,urllib.request
trace,parent,child=sys.argv[1:]
u=urllib.request.build_opener(urllib.request.ProxyHandler({}))
a=time.time_ns(); b=time.time_ns()
with u.open('http://commandes.cloudshop.svc.cluster.local:8080/health',timeout=8) as r:
    assert r.status==200
    r.read()
c=time.time_ns(); d=time.time_ns()
spans=[{'traceId':trace,'spanId':parent,'name':'cloudshop-lab-transaction','kind':1,'startTimeUnixNano':str(a),'endTimeUnixNano':str(d),'status':{'code':1}},{'traceId':trace,'spanId':child,'parentSpanId':parent,'name':'cloudshop-lab-http-health','kind':3,'startTimeUnixNano':str(b),'endTimeUnixNano':str(c),'attributes':[{'key':'http.response.status_code','value':{'intValue':'200'}}],'status':{'code':1}}]
payload={'resourceSpans':[{'resource':{'attributes':[{'key':'service.name','value':{'stringValue':'cloudshop-lab-probe'}}]},'scopeSpans':[{'scope':{'name':'cloudshop-manual-probe'},'spans':spans}]}]}
req=urllib.request.Request('http://cloudshop-traces-collector.cloudshop-tracing.svc.cluster.local:4318/v1/traces',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'},method='POST')
with u.open(req,timeout=10) as r:
    assert r.status==200
    response=json.load(r)
    partial=response.get('partialSuccess',{})
    assert int(partial.get('rejectedSpans',0))==0
print(json.dumps({'http_health':200,'otlp_http':200,'rejected':0,'trace':trace,'parent':parent,'child':child,'warning':partial.get('errorMessage','')}))"""
def need(ok,msg):
    if not ok: raise RuntimeError(msg)
def canonical(ref):
    parts=ref.split('/')
    if '.' not in parts[0] and ':' not in parts[0] and parts[0]!='localhost' or len(parts)==1:
        return 'docker.io/'+('library/' if len(parts)==1 else '')+ref
    return ref

def bundle(path,digest):
    b=path.read_bytes(); need(hashlib.sha256(b).hexdigest()==digest,'SHA256 différent '+path.name)
    docs=[d for d in yaml.safe_load_all(b) if d]; refs=set()
    for d in docs:
        kind=d['kind']; spec=d.get('spec',{})
        pod=spec if kind=='Pod' else spec.get('template',{}).get('spec') if kind in ('Deployment','StatefulSet','DaemonSet','Job','ReplicaSet') else None
        if pod is not None:
            for c in pod.get('containers',[])+pod.get('initContainers',[]): refs.add(c['image']); c['imagePullPolicy']='Never'
    need(refs,'Pas de workloads dans '+path.name); return docs,refs

def collector():
    b=(BASE/'../observability/otel-collector.yaml').read_bytes(); need(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='892cc8de5b6ede80a0fbabb446505485eccbaae8','CR historique différent')
    d=yaml.safe_load(b); d['spec']['imagePullPolicy']='Never'; return d

def match_debug(log,ids):
    # Match the four fields INSIDE each Span block; do not join unrelated lines.
    found={}
    for block in re.split(r'(?m)^[ \t]*Span #\d+[ \t]*$',log)[1:]:
        fields={}
        for k,v in re.findall(r'(?m)^[ \t]*(Trace ID|Parent ID|ID|Name)[ \t]*:[ \t]*([^\r\n]*)$',block):
            if k in fields: break
            fields[k]=v.strip()
        else:
            if fields.get('Trace ID','').lower()!=ids['trace']: continue
            sid=fields.get('ID','').lower(); par=fields.get('Parent ID','').lower(); name=fields.get('Name')
            if sid==ids['parent'] and par in ('','0000000000000000') and name==ROOT: found['parent']=fields
            if sid==ids['child'] and par==ids['parent'] and name==CHILD: found['child']=fields
    return found

def main():
    mode,ga,ta=sys.argv[1:]; v=runpy.run_path(str(BASE/'../volumes/volume.py')); db=runpy.run_path(str(BASE/'../postgresql/db.py'))
    k,obj,uid,name,owned,ready,private,load,save,show,base_ok=(v[x] for x in ('k','obj','uid','name','owned','ready','private','load','save','show','base_ok'))
    git=private(ga,'gitops.'); ts=private(ta,'otel.'); base_ok(git)
    cert,cr=bundle(CACHE/list(PINS)[0],list(PINS.values())[0]); operator,orr=bundle(CACHE/list(PINS)[1],list(PINS.values())[1]); doc=collector()
    schema=next(d for d in operator if d['kind']=='CustomResourceDefinition' and d['metadata']['name']=='opentelemetrycollectors.opentelemetry.io'); props=next(x for x in schema['spec']['versions'] if x['name']=='v1beta1')['schema']['openAPIV3Schema']['properties']['spec']['properties']; need('imagePullPolicy' in props,'CRD sans imagePullPolicy')
    def cache():
        lock=load(CACHE/'versions.lock.json')
        for ref in sorted(cr|orr|{IMAGE}):
            entries=[e for e in lock if canonical(e['ref'])==canonical(ref)]; need(len(entries)==1 and entries[0]['architecture']=='amd64','Lock absent '+ref)
            h=json.loads(subprocess.check_output(['docker','image','inspect',ref],text=True,timeout=20))[0]; need(h['Id']==entries[0]['id'] and h['Architecture']=='amd64','Image hôte différente '+ref)
        wanted={canonical(x) for x in cr|orr|{IMAGE}}
        for n in ('server-0','agent-0','agent-1'):
            rows=subprocess.check_output(['docker','exec','k3d-cloudshop-k8s-'+n,'ctr','-n','k8s.io','images','ls'],text=True,timeout=20).splitlines(); got={x.split()[0] for x in rows if x.split() and 'linux/amd64' in x}; need(wanted<=got,'Images manquantes '+n+' '+str(wanted-got))
    def absent(docs):
        for d in docs:
            m=d['metadata']; kind=d['kind']; n=m['name']
            if m.get('namespace') in (CN,ON,NS): continue # target namespaces checked absent
            if m.get('namespace'):
                need(not k('-n',m['namespace'],'get',kind,n,'--ignore-not-found','-o','name').strip(),'Collision '+kind+'/'+n); continue
            need(kind in ('Namespace','CustomResourceDefinition','ClusterRole','ClusterRoleBinding','MutatingWebhookConfiguration','ValidatingWebhookConfiguration','APIService'),'Objet sans namespace non prévu '+kind)
            need(not k('get',kind,n,'--ignore-not-found','-o','name').strip(),'Collision '+kind+'/'+n)
    def fresh():
        for ns in (CN,ON,NS): need(not k('get','ns',ns,'--ignore-not-found','-o','name').strip(),'Collision '+ns)
        need(not any(re.search(r'\.(?:cert-manager\.io|opentelemetry\.io)$',x) for x in k('get','crd','-o','name').splitlines()),'CRD déjà présentes'); absent(cert+operator); db['capacity'](); need(int(next(l.split()[1] for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:')))>=3*1024**2,'Marge RAM provisoire 3GiB'); cache()
    def apply(ds):
        p=subprocess.run(['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=30s','apply','--server-side','-f','-'],input=yaml.safe_dump_all(ds),text=True,timeout=120); need(p.returncode==0,'Apply partiel possible')
    def poll(fn,seconds):
        end=time.monotonic()+seconds
        while True:
            try: return fn()
            except (RuntimeError,subprocess.CalledProcessError,subprocess.TimeoutExpired,KeyError,ValueError) as e:
                if time.monotonic()>=end: raise
                time.sleep(3)
    def dep(ns,n):
        d=obj('-n',ns,'get','deploy',n); st=d['status']; count=d['spec']['replicas']; need(count==1 and st.get('observedGeneration',0)>=d['metadata']['generation'] and all(st.get(x)==1 for x in ('replicas','updatedReplicas','readyReplicas','availableReplicas')),'Deployment non prêt '+n)
        rs=[x for x in obj('-n',ns,'get','rs')['items'] if owned(x,'Deployment',uid(d)) and x['spec'].get('replicas',0)>0]; need(len(rs)==1,'ReplicaSet inattendu'); ps=[x for x in obj('-n',ns,'get','pods')['items'] if owned(x,'ReplicaSet',uid(rs[0]))]; need(len(ps)==1 and ready(ps[0]),'Pod non prêt'); p=ps[0]; need(all(c['imagePullPolicy']=='Never' for c in p['spec']['containers']+p['spec'].get('initContainers',[])),'Politique pull inattendue'); return d,p
    def dry(d):
        p=subprocess.run(['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s','create','--dry-run=server','-f','-'],input=json.dumps(d),text=True,capture_output=True,timeout=25); need(p.returncode==0,'Dry-run webhook refusé'); return True
    def infra():
        ds={}
        for ns,n in [(CN,'cert-manager'),(CN,'cert-manager-cainjector'),(CN,'cert-manager-webhook'),(ON,'opentelemetry-operator-controller-manager')]:
            d,p=dep(ns,n); ds[n]={'uid':uid(d),'pod':uid(p),'restarts':sum(c['restartCount'] for c in p['status']['containerStatuses'])}
        certs=obj('-n',ON,'get','certificates')['items']; need(bool(certs) and all(any(c['type']=='Ready' and c['status']=='True' for c in x['status'].get('conditions',[])) for x in certs),'Certificat serving non prêt')
        crd=obj('get','crd','opentelemetrycollectors.opentelemetry.io'); need(any(c['type']=='Established' and c['status']=='True' for c in crd['status']['conditions']),'CRD non établie'); return {'deployments':ds,'crd':uid(crd),'certificates':sorted(uid(x) for x in certs)}
    def state():
        need(infra()==load(ts/'infra.json'),'Infrastructure changée'); o=obj('-n',NS,'get','opentelemetrycollector',CR); need(uid(o)==load(ts/'cr.json') and all(o['spec'].get(x)==doc['spec'][x] for x in ('mode','replicas','image','imagePullPolicy','config')),'CR différente'); d,p=dep(NS,DEP); need(owned(d,'OpenTelemetryCollector',uid(o)),'Owner CR différent'); need(len(p['spec']['containers'])==1 and p['spec']['containers'][0]['image']==IMAGE,'Image Collector différente')
        sv=obj('-n',NS,'get','svc',DEP); s=sv['spec']; need(s['type']=='ClusterIP' and s['clusterIP']!='None' and not s.get('externalIPs') and any(x['port']==4318 and x['protocol']=='TCP' for x in s['ports']),'Service OTLP inattendu'); ip=p['status']['podIP']; endpoints=[]
        for sl in obj('-n',NS,'get','endpointslices','-l','kubernetes.io/service-name='+DEP)['items']:
            need(owned(sl,'Service',uid(sv)),'Owner EndpointSlice')
            for e in sl['endpoints']:
                if e.get('conditions',{}).get('ready') is True and not e.get('conditions',{}).get('terminating'): need(e.get('targetRef',{}).get('uid')==uid(p) and ip in e['addresses'],'Endpoint inattendu'); endpoints.append(ip)
        need(endpoints==[ip],'Endpoint OTLP non prêt'); return {'ns':uid(obj('get','ns',NS)),'cr':uid(o),'deployment':uid(d),'pod':name(p),'pod_uid':uid(p),'node':p['spec']['nodeName'],'ip':ip,'service':uid(sv),'restarts':sum(c['restartCount'] for c in p['status']['containerStatuses'])}
    if mode=='prepare':
        need(not list(ts.iterdir()),'Session non vide'); fresh(); save(ts/'prepared.json',True); print('OTEL_PREPARED'); return
    need(load(ts/'prepared.json') is True,'Préparation absente')
    if mode=='install':
        need(not (ts/'install-attempt.json').exists(),'Installation déjà tentée'); fresh(); need(input('Confirmer INSTALLER OTEL : ')=='INSTALLER OTEL','Annulé'); base_ok(git); fresh(); save(ts/'install-attempt.json',True); apply(cert)
        for n in ('cert-manager','cert-manager-cainjector','cert-manager-webhook'): poll(lambda:dep(CN,n),120)
        poll(lambda:dry({'apiVersion':'cert-manager.io/v1','kind':'Issuer','metadata':{'name':'cloudshop-webhook-probe','namespace':CN},'spec':{'selfSigned':{}}}),60)
        need(not k('get','ns',ON,'--ignore-not-found','-o','name').strip(),'Collision Operator'); absent(operator); apply(operator); s=poll(infra,180); save(ts/'infra.json',s); show('OPERATOR_READY',s); return
    if mode=='collector':
        need(infra()==load(ts/'infra.json'),'Infrastructure changée'); need(not (ts/'collector-attempt.json').exists() and not k('get','ns',NS,'--ignore-not-found','-o','name').strip(),'Collision Collector'); need(input('Confirmer CREER COLLECTOR : ')=='CREER COLLECTOR','Annulé'); base_ok(git); save(ts/'collector-attempt.json',True); save(ts/'ns.json',uid(obj('create','namespace',NS))); poll(lambda:dry(doc),60)
        p=subprocess.run(['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=15s','create','-f','-','-o','jsonpath={.metadata.uid}'],input=json.dumps(doc),text=True,capture_output=True,timeout=25); need(p.returncode==0 and p.stdout.strip(),'Création CR échouée'); save(ts/'cr.json',p.stdout.strip()); s=poll(state,120); need(s['ns']==load(ts/'ns.json'),'Namespace changé'); save(ts/'ready.json',s); show('COLLECTOR_READY',s); return
    s=load(ts/'ready.json'); need(state()==s,'Collector changé')
    if mode=='trace':
        need(not (ts/'trace-attempt.json').exists(),'Trace déjà tentée'); need(input('Confirmer ENVOYER TRACE : ')=='ENVOYER TRACE','Annulé'); base_ok(git); need(state()==s,'Collector changé'); ids={'trace':secrets.token_hex(16),'parent':secrets.token_hex(8),'child':secrets.token_hex(8)}; need(all(int(x,16)>0 for x in ids.values()) and ids['parent']!=ids['child'],'IDs invalides'); save(ts/'trace-attempt.json',ids)
        ps=obj('-n','cloudshop','get','pods','-l','app=catalogue')['items']; need(len(ps)==1 and ready(ps[0]),'Catalogue non prêt'); response=json.loads(k('-n','cloudshop','exec',name(ps[0]),'-c','catalogue','--','python','-c',PROBE,ids['trace'],ids['parent'],ids['child'])); need(all(response.get(x)==y for x,y in {**ids,'http_health':200,'otlp_http':200,'rejected':0}.items()),'Réponse probe invalide'); show('OTLP_RESPONSE',response); save(ts/'accepted.json',response)
        end=time.monotonic()+60
        while True:
            log=k('-n',NS,'logs',s['pod'],'--since=5m','--tail=4000'); evidence=match_debug(log,ids); hits=sorted(evidence)
            if hits==['child','parent'] or time.monotonic()>=end: break
            time.sleep(2)
        need(state()==s,'Collector changé'); base_ok(git); verdict='CORRELATED_TEST_SPANS_MATCH' if hits==['child','parent'] else 'TRACE_EXPORT_PARTIAL'; save(ts/'result.json',{'ids':ids,'hits':hits,'fields':evidence,'verdict':verdict}); show('DEBUG_EVIDENCE',{'ids':ids,'hits':hits,'fields':evidence}); print(verdict); return
    need(mode=='final','Mode inconnu'); result=load(ts/'result.json'); accepted=load(ts/'accepted.json'); need(result['ids']==load(ts/'trace-attempt.json') and all(accepted.get(k)==v for k,v in result['ids'].items()) and accepted['rejected']==0 and accepted['http_health']==accepted['otlp_http']==200 and result['verdict']==('CORRELATED_TEST_SPANS_MATCH' if result['hits']==['child','parent'] else 'TRACE_EXPORT_PARTIAL'),'Preuves incohérentes'); base_ok(git); db['capacity'](); show('OTEL_RETAINED',s); print('J3_PM03_RETAINED — '+result['verdict'])
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver objets et preuves ; aucune relance aveugle.',file=sys.stderr); sys.exit(1)
