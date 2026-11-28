"""J2-PM-02: read-only structural checks and synthetic application probes."""
import json, runpy, subprocess, sys, time, uuid
from pathlib import Path
BASE=Path(__file__).resolve().parent
NS='cloudshop'
CTX='k3d-cloudshop-k8s'
IMAGE='docker.io/library/cloudshop-commandes:'
REV='deployment.kubernetes.io/revision'

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def k(*args):
    return subprocess.check_output(['kubectl','--context',CTX,'--request-timeout=15s',*args],text=True,timeout=25)

def obj(*args): return json.loads(k(*args,'-o','json'))

def command(*args): return k('-n',NS,*args)

def deployment(): return obj('-n',NS,'get','deploy','commandes')

def template(t):
    # Ignore only controller-generated hash on the ReplicaSet template.
    t=json.loads(json.dumps(t))
    t['metadata'].get('labels',{}).pop('pod-template-hash',None)
    return t

def same_except_image(a,b):
    a,b=template(a),template(b)
    for t in (a,b):
        c=t['spec']['containers']
        require(len(c)==1 and c[0]['name']=='commandes','Conteneur inattendu')
        c[0].pop('image')
    return a==b

def revision_target(d,rs,rev):
    require(rev.isascii() and rev.isdecimal() and int(rev)>0,'Révision positive attendue')
    owned=[r for r in rs if any(o.get('controller') is True and o['kind']=='Deployment' and o['uid']==d['metadata']['uid'] for o in r['metadata'].get('ownerReferences',[]))]
    found=[r for r in owned if r['metadata'].get('annotations',{}).get(REV)==rev]
    require(len(found)==1,'Révision non unique ou absente')
    t=found[0]['spec']['template']
    require([c['image'] for c in t['spec']['containers']]==[IMAGE+'1.0'] and same_except_image(t,d['spec']['template']),'Template cible différent hors image')
    return found[0]

INFO='import json,urllib.request; u=urllib.request.build_opener(urllib.request.ProxyHandler({})); print(json.dumps(json.load(u.open("http://127.0.0.1:8080/info",timeout=5))))'
ORDER='import json,urllib.request; u=urllib.request.build_opener(urllib.request.ProxyHandler({})); q=urllib.request.Request("http://127.0.0.1:8080/api/orders",data=b\'{"product_id":"P01","quantity":2}\',headers={"Content-Type":"application/json"}); r=u.open(q,timeout=5); print(json.dumps({"http":r.status,"body":json.load(r)},ensure_ascii=False))'
GET404='''import sys,urllib.request,urllib.error
u=urllib.request.build_opener(urllib.request.ProxyHandler({}))
try:
    u.open("http://127.0.0.1:8080"+sys.argv[1],timeout=5)
except urllib.error.HTTPError as e:
    if e.code!=404: raise
    print("HTTP=404")
else: raise RuntimeError("404 attendu")'''

def order_ok(data,version):
    msg='Commande simulée acceptée'+(' — Merci pour votre commande' if version=='1.1' else '')
    return data.get('product_id')=='P01' and data.get('quantity')==2 and data.get('total_cents')==5000 and data.get('order_version')==version and data.get('message')==msg

def state(version):
    require(version in ('1.0','1.1'),'Version inconnue')
    r=runpy.run_path(str(BASE/'../../day-01/recovery/recover-one.py'))
    snap=r['snapshot']; snap.__globals__['EXPECTED_IMAGES']['commandes']=IMAGE+version
    s=snap()
    require(len(obj('-n',NS,'get','pods')['items'])==4,'Pods supplémentaires')
    d=deployment(); c=d['spec']['template']['spec']['containers']
    require(len(c)==1 and c[0]['name']=='commandes' and c[0]['image']==IMAGE+version and c[0]['imagePullPolicy']=='Never','Template Commandes inattendu')
    require(d['spec']['strategy']=={'type':'RollingUpdate','rollingUpdate':{'maxSurge':'25%','maxUnavailable':'25%'}},'Stratégie initiale attendue')
    require(d['metadata']['uid']==s['deployments']['commandes']['uid'] and d['metadata']['generation']==s['deployments']['commandes']['generation'],'Deployment changé pendant relevé')
    rev=d['metadata']['annotations'][REV]
    require(rev.isascii() and rev.isdecimal() and int(rev)>0,'Révision invalide')
    if version=='1.0':
        active=revision_target(d,obj('-n',NS,'get','rs')['items'],rev)
        require(active['metadata']['uid']==s['replicasets']['commandes'],'Révision active incohérente')
    for app,expected in (('catalogue','1.0'),('commandes',version)):
        for name,p in s['pods'][app].items():
            info=json.loads(command('exec',name,'-c',app,'--','python','-c',INFO))
            require(info.get('component')==app and info.get('version')==expected and info.get('instance')==name,'Identité/version /info incorrecte')
            if app=='catalogue': require(info.get('shop_message')=='Bienvenue dans CloudShop','Message Catalogue inattendu')
            print('INFO',name,p['uid'],info,flush=True)
    cat=next(iter(s['pods']['catalogue']))
    order=json.loads(command('exec',cat,'-c','catalogue','--','python','-c',ORDER))
    require(order['http']==200 and order_ok(order['body'],version) and order['body']['order_instance'] in s['pods']['commandes'],'Commande inattendue')
    require(snap()==s and deployment()['metadata']['annotations'][REV]==rev,'État changé pendant contrôle')
    print('STATE',version,json.dumps(s,sort_keys=True),flush=True)
    print('REVISION',rev,'ORDER',json.dumps(order,ensure_ascii=False),flush=True)
    return s,d

def matches(line,path,marker,name,version):
    try:
        outer=json.loads(line[line.index('{'):]); _,stream,flag,message=outer['message'].split(' ',3); data=json.loads(message)
        return outer['source_path'].startswith(path) and stream=='stdout' and flag=='F' and data['component']=='commandes' and data['instance']==name and data['path']==marker and data['status']==404 and data['version']==version
    except (ValueError,KeyError,TypeError,AttributeError): return False

def log_proof(version):
    s,_=state(version)
    name=sorted(s['pods']['commandes'])[0]; p=s['pods']['commandes'][name]
    path=f"/var/log/pods/cloudshop_{name}_{p['uid']}/commandes/"
    time.sleep(10) # tail discovery; not a guarantee
    marker='/rollout-probe-'+uuid.uuid4().hex
    require(command('exec',name,'-c','commandes','--','python','-c',GET404,marker).strip()=='HTTP=404','404 attendu')
    print('SOURCE',name,p['node'],version,marker,flush=True)
    deadline=time.monotonic()+60
    while True:
        lines=k('-n','cloudshop-logging','logs','deployment/fluentd-receiver','--since=5m').splitlines()
        hit=next((x for x in lines if matches(x,path,marker,name,version)),None)
        if hit:
            print('CENTRAL',hit,flush=True); return
        require(time.monotonic()<deadline,'Marqueur absent')
        time.sleep(2)

if __name__=='__main__':
    try:
        require(len(sys.argv)==3,'Modes : state VERSION | undo REVISION | logs VERSION')
        mode,value=sys.argv[1:]
        if mode=='state': state(value)
        elif mode=='logs': log_proof(value)
        elif mode=='undo':
            s,d=state('1.1'); rs=obj('-n',NS,'get','rs')['items']; target=revision_target(d,rs,value)
            require(target['spec'].get('replicas',0)==0,'Ancien RS inactif attendu')
            print('UNDO_TARGET',value,target['metadata']['name'],target['metadata']['uid'],'— contrôle seulement')
        else: raise RuntimeError('Mode inconnu')
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); sys.exit(1)
