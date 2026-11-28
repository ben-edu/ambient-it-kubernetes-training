"""J2-PM-01: no object mutations; two synthetic GETs and central log proof."""
import json, subprocess, sys, time, uuid
CTX='k3d-cloudshop-k8s'
NS='cloudshop'
LOG='cloudshop-logging'
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def k(*args):
    return subprocess.check_output(['kubectl','--context',CTX,'--request-timeout=15s',*args],text=True,timeout=25)
def obj(*args):
    return json.loads(k(*args,'-o','json'))
def sources():
    ps=obj('-n',NS,'get','pods')['items']
    require(len(ps)==4,'Quatre Pods applicatifs attendus')
    out=[]
    for p in ps:
        m=p['metadata']; app=m.get('labels',{}).get('app')
        require(app in ('catalogue','commandes') and not m.get('deletionTimestamp') and p['status']['phase']=='Running' and any(c['type']=='Ready' and c['status']=='True' for c in p['status']['conditions']),'Pod inattendu')
        require([c['image'] for c in p['spec']['containers']]==['docker.io/library/cloudshop-'+app+':1.0'],'Image inattendue')
        node=p['spec']['nodeName']; require(node in {'k3d-cloudshop-k8s-'+n for n in ('server-0','agent-0','agent-1')},'Nœud inattendu')
        path=f"/var/log/pods/{NS}_{m['name']}_{m['uid']}/{app}/"
        out.append((node,m['name'],app,path))
    require(sum(p[2]=='catalogue' for p in out)==1,'Catalogue inattendu')
    return sorted(out)
def preflight():
    for node,name,app,path in sources():
        subprocess.run(['docker','exec',node,'sh','-ec','test -d "$1"; ls "$1"*.log >/dev/null','sh',path],check=True,timeout=10)
        print('CRI_PATH_OK',node,path)
def select(ps):
    first=next(p for p in ps if p[2]=='catalogue')
    other=next((p for p in ps if p[0]!=first[0]),None)
    return [first,other] if other else [first]
def matches(line, path, marker, name, app):
    try:
        record=json.loads(line[line.index('{'):])
        if not record['source_path'].startswith(path): return False
        t,stream,flag,message=record['message'].split(' ',3)
        data=json.loads(message)
        return stream=='stdout' and flag=='F' and data['path']==marker and data['status']==404 and data['instance']==name and data['component']==app and data['version']=='1.0'
    except (ValueError,KeyError,TypeError,AttributeError): return False
def verify():
    ps=sources()
    ds=obj('-n',LOG,'get','ds','fluentd-collector')
    st=ds['status']
    require(all(st.get(x)==3 for x in ('desiredNumberScheduled','currentNumberScheduled','updatedNumberScheduled','numberReady')) and st.get('observedGeneration',0)>=ds['metadata']['generation'],'Collecteurs non convergés')
    dep=obj('-n',LOG,'get','deploy','fluentd-receiver')
    require(dep['spec']['replicas']==1 and dep['status'].get('readyReplicas')==1 and dep['status'].get('observedGeneration',0)>=dep['metadata']['generation'],'Receiver non convergé')
    svc=obj('-n',LOG,'get','svc','fluentd-receiver')['spec']
    require(svc['type']=='ClusterIP' and svc['selector']=={'app':'fluentd-receiver'} and svc['ports'][0]['port']==24224 and not svc.get('externalIPs'),'Service inattendu')
    time.sleep(10) # découverte tail ; durée à mesurer
    targets=select(ps)
    markers=[]
    code='import sys,urllib.request,urllib.error; u=urllib.request.build_opener(urllib.request.ProxyHandler({})); exec("try:\\n u.open(\\"http://127.0.0.1:8080\\"+sys.argv[1],timeout=5)\\nexcept urllib.error.HTTPError as e:\\n assert e.code==404; print(\\"HTTP=404\\")\\nelse:\\n raise RuntimeError(\\"404 attendu\\")")'
    for node,name,app,path in targets:
        marker='/logging-probe-'+uuid.uuid4().hex
        result=k('-n',NS,'exec',name,'-c',app,'--','python','-c',code,marker)
        require(result.strip()=='HTTP=404','Réponse inattendue')
        markers.append((node,name,app,path,marker))
        print('SOURCE',node,name,marker,result.strip(),flush=True)
    deadline=time.monotonic()+60
    while True:
        lines=k('-n',LOG,'logs','deployment/fluentd-receiver','--since=5m').splitlines()
        hits=[next((line for line in lines if matches(line,path,marker,name,app)),None) for node,name,app,path,marker in markers]
        if all(hits): break
        require(time.monotonic()<deadline,'Marqueur central absent')
        time.sleep(2)
    require(sources()==ps,'Sources modifiées pendant test')
    for item,line in zip(markers,hits): print('CENTRAL',item[0],line)
    print('DISTRIBUTED_LOGS_PASS' if len(targets)==2 else 'LOCAL_LOG_ONLY_PARTIAL')
if __name__=='__main__':
    try:
        require(len(sys.argv)==2 and sys.argv[1] in ('preflight','verify'),'Mode inconnu')
        {'preflight':preflight,'verify':verify}[sys.argv[1]]()
    except Exception as e:
        print('STOP:',e,file=sys.stderr); sys.exit(1)
