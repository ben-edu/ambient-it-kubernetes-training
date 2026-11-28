"""J2-AM-05 verification. Mutates only in explicitly confirmed cleanup mode."""
import json, subprocess, sys, time
NS = 'cloudshop'
CTX = 'k3d-cloudshop-k8s'
KEY = 'training.cloudshop/controller'
NODES = {'k3d-cloudshop-k8s-'+n for n in ('server-0','agent-0','agent-1')}
TARGETS = {'batch':('job','lab-calcul','Job'), 'replica':('rs','lab-workers','ReplicaSet'), 'daemon':('ds','lab-agents','DaemonSet')}
IMAGE = 'docker.io/library/cloudshop-commandes:1.0'
RESULT = 'SUM_SQUARES=333338333350000'

def require(ok, msg):
    if not ok: raise RuntimeError(msg)

def k(*args, timeout=20):
    return subprocess.check_output(['kubectl','--context',CTX,'--request-timeout=15s',*args],text=True,timeout=timeout)

def obj(*args):
    return json.loads(k(*args,'-o','json'))

def condition(o, name):
    return any(c['type']==name and c['status']=='True' for c in o.get('status',{}).get('conditions',[]))

def eligible():
    ns = obj('get','nodes')['items']
    require({n['metadata']['name'] for n in ns}==NODES,'Nœuds inattendus')
    for n in ns:
        require(condition(n,'Ready') and n['metadata'].get('labels',{}).get('kubernetes.io/os')=='linux' and not n['spec'].get('unschedulable') and not any(t['effect'] in ('NoSchedule','NoExecute') for t in n['spec'].get('taints',[])), 'Trois nœuds Ready Linux sans taint bloquant attendus pour ce TP')
    return NODES

def start():
    eligible()
    require(not obj('-n',NS,'get','pods,deployments,rs,ds,jobs,svc','-l',KEY)['items'],'Collision label TP')
    for kind,name,_ in TARGETS.values():
        require(not k('-n',NS,'get',kind,name,'--ignore-not-found','-o','name').strip(),'Collision '+name)
    print('CONTROLLERS_START_OK — contrôles en lecture seule')

def target(group):
    kind,name,api_kind = TARGETS[group]
    o = obj('-n',NS,'get',kind,name)
    m, spec = o['metadata'], o['spec']
    require(m['name']==name and m['namespace']==NS and m.get('labels',{}).get(KEY)==group and not m.get('ownerReferences') and not m.get('deletionTimestamp'),'Contrôleur inattendu '+name)
    require(spec['template']['metadata']['labels'].get(KEY)==group and not spec['template']['metadata']['labels'].get('app'),'Label template inattendu')
    require([c['image'] for c in spec['template']['spec']['containers']]==[IMAGE],'Image inattendue')
    if group!='batch': require(spec['selector']=={'matchLabels':{KEY:group}},'Selector inattendu')
    return o

def check_owned(pods, o, group, count):
    uid=o['metadata']['uid']; name=o['metadata']['name']; kind=TARGETS[group][2]
    require(len(pods)==count,'Nombre de Pods inattendu')
    for p in pods:
        m=p['metadata']
        require(not m.get('deletionTimestamp') and m.get('labels',{}).get(KEY)==group and not m.get('labels',{}).get('app'),'Pod hors TP')
        require(any(r.get('controller') is True and r['uid']==uid and r['kind']==kind and r['name']==name for r in m.get('ownerReferences',[])),'Propriétaire inattendu')
        require([c['image'] for c in p['spec']['containers']]==[IMAGE],'Image Pod inattendue')
    return pods

def pods_for(o, group, count):
    return check_owned(obj('-n',NS,'get','pods','-l',KEY+'='+group)['items'],o,group,count)

def ready(p):
    return p['status'].get('phase')=='Running' and condition(p,'Ready')

def job():
    o=target('batch'); st=o['status']; require(condition(o,'Complete') and st.get('succeeded')==1 and not st.get('failed') and not st.get('active'),'Job non terminé avec succès')
    p=pods_for(o,'batch',1)[0]; require(p['status']['phase']=='Succeeded' and p['status']['containerStatuses'][0]['state']['terminated']['exitCode']==0,'Sortie Job inattendue')
    log=k('-n',NS,'logs',p['metadata']['name'],'-c','calcul').strip(); require(log==RESULT,'Calcul inattendu')
    print('JOB_RESULT',o['metadata']['uid'],p['metadata']['name'],log)

def rs(count):
    o=target('replica'); s=o['status']; require(o['spec']['replicas']==count and s.get('observedGeneration',0)>=o['metadata']['generation'] and s.get('replicas')==count and s.get('readyReplicas')==count,'ReplicaSet non convergé')
    ps=pods_for(o,'replica',count); require(all(ready(p) for p in ps),'Pods ReplicaSet non prêts')
    print('RS_READY',count,o['metadata']['uid'],[(p['metadata']['name'],p['spec']['nodeName']) for p in ps])

def ds():
    eligible(); o=target('daemon'); s=o['status']; require(s.get('observedGeneration',0)>=o['metadata']['generation'] and all(s.get(k)==3 for k in ('desiredNumberScheduled','currentNumberScheduled','updatedNumberScheduled','numberReady')) and s.get('numberMisscheduled',0)==0,'DaemonSet non convergé')
    ps=pods_for(o,'daemon',3); require(all(ready(p) for p in ps) and {p['spec']['nodeName'] for p in ps}==NODES,'Un Pod prêt par nœud attendu')
    for p in ps:
        node=p['spec']['nodeName']; log=k('-n',NS,'logs',p['metadata']['name'],'-c','agent').strip(); require(log=='AGENT_NODE='+node,'Nœud log incohérent')
        print('DS_NODE',node,p['metadata']['name'],log)
    print('DS_READY',o['metadata']['uid'])

def cleanup():
    before={g:target(g)['metadata']['uid'] for g in TARGETS}
    for g,uid in before.items():
        require(input('UID noté à la création de '+TARGETS[g][1]+' : ').strip()==uid,'UID non confirmé')
    require(input('Confirmer par SUPPRIMER CONTROLEURS TP : ')=='SUPPRIMER CONTROLEURS TP','Confirmation refusée')
    for g in ('daemon','replica','batch'):
        require(target(g)['metadata']['uid']==before[g],'UID changé')
        kind,name,_=TARGETS[g]
        # Longer request timeout for foreground deletion; no retry or force.
        print(subprocess.check_output(['kubectl','--context',CTX,'-n',NS,'delete',kind,name,'--cascade=foreground','--timeout=45s'],text=True,timeout=55),end='',flush=True)
    require(not obj('-n',NS,'get','pods,deployments,rs,ds,jobs,svc','-l',KEY)['items'],'Objets TP encore présents')
    print('CONTROLLERS_TP_RETIRES — vérifier CloudShop séparément')

if __name__=='__main__':
    try:
        require(len(sys.argv)==2 and sys.argv[1] in ('start','job','rs1','rs3','ds','cleanup'),'Mode inconnu')
        {'start':start,'job':job,'rs1':lambda:rs(1),'rs3':lambda:rs(3),'ds':ds,'cleanup':cleanup}[sys.argv[1]]()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); print('Conserver les sorties ; aucune relance de mutation aveugle.',file=sys.stderr); sys.exit(1)
