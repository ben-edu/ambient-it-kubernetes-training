"""J3-PM-01: use existing Fluentd; one synthetic GET per selected node, no object mutations."""
import json, math, re, runpy, subprocess, sys, time, uuid
from pathlib import Path
BASE=Path(__file__).resolve().parent
FIELDS={'component','version','instance','method','path','status','duration_ms'}
PROBE="""import sys,urllib.request,urllib.error
u=urllib.request.build_opener(urllib.request.ProxyHandler({}))
try:
    with u.open('http://127.0.0.1:8080'+sys.argv[1],timeout=5) as r: print('HTTP='+str(r.status))
except urllib.error.HTTPError as e: print('HTTP='+str(e.code))"""
def stamp(t):
    m=re.fullmatch(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,9}))?Z',t)
    if not m: raise ValueError('UTC timestamp')
    return m[1]+'.'+(m[2] or '').ljust(9,'0')+'Z'
def event(raw,target):
    d=json.loads(raw)
    if not isinstance(d,dict) or set(d)!=FIELDS: raise ValueError('JSON fields')
    if (d['component'],d['version'],d['instance'],d['method'],d['path'],d['status'])!=(target['app'],'1.0',target['pod'],'GET',target['marker'],404): raise ValueError('Target')
    if type(d['duration_ms']) not in (int,float) or not math.isfinite(d['duration_ms']) or d['duration_ms']<0: raise ValueError('Duration')
    return d

def local(lines,target):
    hits=[]
    for line in lines.splitlines():
        try:
            t,raw=line.split(' ',1); hits.append({'timestamp':stamp(t),'event':event(raw,target)})
        except (ValueError,TypeError,KeyError): continue
    return hits

def central(lines,target,source):
    hits=[]
    for line in lines.splitlines():
        try:
            d=json.loads(line[line.index('{'):]); path=d['source_path']; t,stream,flag,raw=d['message'].split(' ',3)
            if not isinstance(path,str) or not path.startswith(target['prefix']) or stream!='stdout' or flag!='F': continue
            if {'timestamp':stamp(t),'event':event(raw,target)}==source: hits.append(path)
        except (ValueError,TypeError,KeyError,AttributeError): continue
    return hits

def verdict(targets,results):
    nodes={t['node'] for t,r in zip(targets,results) if r.get('source') and r.get('central_paths')}
    if len(nodes)>=2: return 'DISTRIBUTED_LOGS_MATCH'
    if nodes: return 'LOCAL_LOG_ONLY_PARTIAL'
    return 'NO_MATCH_IN_WINDOW'

def main():
    mode,ga,la=sys.argv[1:]; v=runpy.run_path(str(BASE/'../volumes/volume.py')); p=runpy.run_path(str(BASE/'../../day-02/logging/probe.py')); check=runpy.run_path(str(BASE/'../../day-02/day-end/check.py'))
    require,k,obj,private,load,save,show=(v[x] for x in ('require','k','obj','private','load','save','show'))
    git=private(ga,'gitops.'); ls=private(la,'fluentd.'); v['base_ok'](git)
    def state():
        sources=p['sources'](); logging=check['logging_state'](obj,v['owned']); ns='cloudshop-logging'
        resources={kind+'/'+name: v['uid'](obj('-n',ns,'get',kind,name)) for kind,name in [('cm','fluentd-config'),('svc','fluentd-receiver'),('ds','fluentd-collector'),('deploy','fluentd-receiver')]}
        resources['namespace']=v['uid'](obj('get','ns',ns))
        pods={v['name'](o):{'uid':v['uid'](o),'node':o['spec']['nodeName'],'restarts':sum(c['restartCount'] for c in o['status']['containerStatuses'])} for o in obj('-n',ns,'get','pods')['items']}
        return {'sources':[list(x) for x in sources],'logging':logging,'resources':resources,'pods':pods}
    if mode=='plan':
        require(not list(ls.iterdir()),'Session Fluentd non vide'); s=state(); p['preflight'](); require(state()==s,'Etat changé'); targets=[dict(zip(('node','pod','app','prefix'),x),marker='/j3-logging-'+uuid.uuid4().hex) for x in p['select']([tuple(x) for x in s['sources']])]; save(ls/'plan.json',{'state':s,'targets':targets}); show('PLAN',targets); return
    plan=load(ls/'plan.json'); s=plan['state']; targets=plan['targets']; require(state()==s,'Etat Fluentd ou sources changé')
    if mode=='emit':
        require(not (ls/'attempt.json').exists(),'Emission déjà tentée'); require(input('Confirmer EMETTRE LOGS : ')=='EMETTRE LOGS','Annulé'); v['base_ok'](git); require(state()==s,'Etat changé'); save(ls/'attempt.json',targets)
        for t in targets:
            result=k('-n','cloudshop','exec',t['pod'],'-c',t['app'],'--','python','-c',PROBE,t['marker']).strip(); show('HTTP_SOURCE',{**t,'response':result}); require(result=='HTTP=404','Réponse inattendue')
        save(ls/'emitted.json',True); return
    require(load(ls/'emitted.json') is True,'Emission non prouvée')
    if mode=='collect':
        require(not (ls/'result.json').exists(),'Collecte déjà relevée'); deadline=time.monotonic()+60; results=[]
        while True:
            lines=k('-n','cloudshop-logging','logs',s['logging']['receiver'],'-c','fluentd','--since=10m','--tail=4000'); results=[]
            for t in targets:
                src=local(k('-n','cloudshop','logs',t['pod'],'-c',t['app'],'--timestamps','--since=10m','--tail=1000'),t)
                require(len(src)<=1,'Plusieurs lignes source pour un GET unique')
                results.append({'source':src[0] if src else None,'central_paths':central(lines,t,src[0]) if src else []})
            if all(r['central_paths'] for r in results) or time.monotonic()>=deadline: break
            time.sleep(2)
        require(state()==s,'Etat changé durant collecte'); v['base_ok'](git); result=verdict(targets,results); save(ls/'result.json',{'results':results,'verdict':result})
        for t,r in zip(targets,results): show('LOG_EVIDENCE',{**t,**r})
        print(result,flush=True); return
    require(mode=='final','Mode inconnu'); result=load(ls/'result.json'); require(verdict(targets,result['results'])==result['verdict'],'Preuves incohérentes'); v['base_ok'](git); show('LOGGING_RETAINED',s['resources']); print('J3_PM01_RETAINED — '+result['verdict'],flush=True)
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver la session et les objets ; aucune relance aveugle.',file=sys.stderr); sys.exit(1)
