"""J3-AM-05: bounded reads only; no new workload, HTTP probe or trace."""
import json,math,re,runpy,subprocess,sys
from pathlib import Path
BASE=Path(__file__).resolve().parent
FIELDS={'component','version','instance','method','path','status','duration_ms'}
def stamp(s):
    m=re.fullmatch(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,9}))?Z',s)
    if not m: raise ValueError('Horodatage UTC inattendu')
    return m[1]+'.'+(m[2] or '').ljust(9,'0')+'Z'
def event(text,pod):
    d=json.loads(text)
    if not isinstance(d,dict) or set(d)!=FIELDS: raise ValueError('Format')
    if (d['component'],d['version'],d['instance'],d['method'],d['path'],d['status'])!=('catalogue','1.0',pod,'GET','/health',200): raise ValueError('Événement hors cible')
    if type(d['duration_ms']) not in (int,float) or not math.isfinite(d['duration_ms']) or d['duration_ms']<0: raise ValueError('Durée invalide')
    return d

def correlate(source,central,pod,prefix):
    src=[]; dst=[]
    for line in source.splitlines():
        try:
            t,body=line.split(' ',1); src.append((stamp(t),event(body,pod)))
        except (ValueError,TypeError,KeyError): continue
    for line in central.splitlines():
        try:
            r=json.loads(line[line.index('{'):]); path=r['source_path']; t,stream,flag,body=r['message'].split(' ',3)
            if not isinstance(path,str) or not path.startswith(prefix) or stream!='stdout' or flag!='F': continue
            dst.append((stamp(t),event(body,pod)))
        except (ValueError,TypeError,KeyError,AttributeError): continue
    for t,d in reversed(src):
        count=dst.count((t,d))
        if count:
            return {'source_timestamp':t,'event':d,'receiver_copies_in_window':count}
    return None

def main():
    mode,session_arg=sys.argv[1:]; v=runpy.run_path(str(BASE/'../volumes/volume.py'))
    session=v['private'](session_arg,'gitops.'); v['base_ok'](session); k=v['k']
    if mode=='logs':
        p=runpy.run_path(str(BASE/'../../day-02/logging/probe.py')); sources=p['sources']()
        node,pod,app,prefix=next(x for x in sources if x[2]=='catalogue')
        state=runpy.run_path(str(BASE/'../../day-02/day-end/check.py'))['logging_state'](v['obj'],v['owned'])
        source=k('-n','cloudshop','logs',pod,'-c','catalogue','--timestamps','--tail=100')
        central=k('-n','cloudshop-logging','logs',state['receiver'],'-c','fluentd','--tail=1000')
        result=correlate(source,central,pod,prefix)
        v['require'](p['sources']()==sources,'Sources changées pendant observation')
        v['require'](runpy.run_path(str(BASE/'../../day-02/day-end/check.py'))['logging_state'](v['obj'],v['owned'])==state,'Receiver changé')
        v['base_ok'](session)
        if result: v['show']('MATCHED_LOG',{'node':node,'pod':pod,'receiver':state['receiver'],**result})
        else: print('NO_MATCH_IN_WINDOW — ne prouve ni perte ni panne')
    elif mode=='metrics':
        ok=0
        for args in [('top','nodes'),('top','pods','-n','cloudshop'),('top','pods','-n','cloudshop-db')]:
            print('ACTION kubectl',' '.join(args),flush=True)
            try:
                print(k(*args),end='',flush=True); ok+=1
            except (subprocess.CalledProcessError,subprocess.TimeoutExpired): print('METRIC_QUERY_UNAVAILABLE',flush=True)
        v['base_ok'](session); print('METRICS_QUERIES_OK='+str(ok)+'/3 — vérifier les lignes et valeurs réelles')
    else: raise RuntimeError('Mode inconnu')
if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); sys.exit(1)
