"""Read-only storage prerequisites; execute through check.sh after J2 gate."""
import json,subprocess,sys

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def validate(sc,pv,pvc,namespaces,dep):
    require(sc['metadata']['name']=='local-path' and sc['provisioner']=='rancher.io/local-path','StorageClass inattendue')
    require(sc.get('volumeBindingMode')=='WaitForFirstConsumer' and sc.get('reclaimPolicy')=='Delete','Politique stockage différente')
    require(sc['metadata'].get('annotations',{}).get('storageclass.kubernetes.io/is-default-class')=='true','local-path non default')
    require(not pv and not pvc,'PV/PVC préexistants : conserver et diagnostiquer')
    require(not {'cloudshop-storage','cloudshop-db'}.intersection(namespaces),'Namespace stockage/DB déjà présent')
    st=dep['status']; count=dep['spec']['replicas']
    require(count==1 and st.get('observedGeneration',0)>=dep['metadata']['generation'] and all(st.get(k)==count for k in ('replicas','updatedReplicas','readyReplicas','availableReplicas')),'Provisioner local-path non convergé')

def obj(*args):
    return json.loads(subprocess.check_output(['kubectl','--context','k3d-cloudshop-k8s','--request-timeout=10s',*args,'-o','json'],text=True,timeout=20))

def main():
    sc=obj('get','storageclass','local-path')
    pv=obj('get','pv')['items']; pvc=obj('get','pvc','-A')['items']
    ns={x['metadata']['name'] for x in obj('get','ns')['items']}
    dep=obj('-n','kube-system','get','deployment','local-path-provisioner')
    validate(sc,pv,pvc,ns,dep)
    print('J3_STORAGE_INVENTORY_MATCH — aucune création, aucune preuve de persistance')

if __name__=='__main__':
    try: main()
    except (Exception,KeyboardInterrupt) as e:
        print('STOP:',e,file=sys.stderr); sys.exit(1)
