#!/usr/bin/env python3
"""PREP C03: import the 13 remaining runtime images into the existing dedicated cluster."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

NODES=('server-0','agent-0','agent-1')
SKIP={'docker.io/library/cloudshop-monolith:1.0','docker.io/library/cloudshop-catalogue:1.0','docker.io/library/cloudshop-commandes:1.0','docker.io/library/registry:3','docker.io/rancher/k3s:v1.35.5-k3s1','docker.io/library/python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df'}

def need(ok,msg):
    if not ok: raise ValueError(msg)

def canonical(ref):
    need(bool(re.fullmatch(r'[A-Za-z0-9._:/@-]+',ref)) and not ref.startswith('-'),'référence invalide')
    if '/' not in ref: return 'docker.io/library/'+ref
    first=ref.split('/')[0]
    return ref if '.' in first or ':' in first or first=='localhost' else 'docker.io/'+ref

def select(lock):
    refs=[canonical(e['ref']) for e in lock]
    need(len(lock)==19 and len(set(refs))==19 and SKIP<=set(refs),'lock 19 références / six exclusions attendu')
    for e in lock:
        need(e['architecture']=='amd64' and bool(re.fullmatch(r'sha256:[0-9a-f]{64}',e['id'])),'lock invalide')
    wanted=[e for e in lock if canonical(e['ref']) not in SKIP]
    need(len(wanted)==13,'13 références futures attendues')
    return wanted

def run(*args,timeout=30): return subprocess.check_output(args,text=True,timeout=timeout).strip()
def guard(base):
    subprocess.run(['bash',str(base/'../exposure/guard.sh')],check=True,timeout=60)
    need(run('docker','version','--format','{{.Server.Version}}')=='29.10.0','Docker version')
    kube=('kubectl','--context','k3d-cloudshop-k8s','--request-timeout=10s')
    nodes=json.loads(run(*kube,'get','nodes','-o','json'))['items']
    need(len(nodes)==3 and all(any(c['type']=='Ready' and c['status']=='True' for c in n['status']['conditions']) for n in nodes),'nodes non Ready')
    namespaces={x['metadata']['name'] for x in json.loads(run(*kube,'get','ns','-o','json'))['items']}
    need('cloudshop' in namespaces and not namespaces & {'argocd','cloudshop-gitops','cloudshop-volumes','cloudshop-storage','cloudshop-db','cloudshop-metrics','cloudshop-tracing','cert-manager','opentelemetry-operator-system'},'phase J1 après déploiement seulement')

def node_refs(node):
    raw=run('docker','exec','k3d-cloudshop-k8s-'+node,'ctr','-n','k8s.io','images','ls')
    out={}
    for line in raw.splitlines()[1:]:
        fields=line.split()
        need(len(fields)>=5,'format ctr inattendu')
        if fields[0] in out: raise ValueError('référence ctr en double')
        # SIZE can include a space (e.g. 10.1 MiB); locate platform tokens, not a fixed column.
        out[fields[0]]=any('linux/amd64' in x.split(',') for x in fields[3:])
    return out

def audit(wanted,mode):
    expected={canonical(e['ref']) for e in wanted}
    for n in NODES:
        refs=node_refs(n); present=expected & refs.keys()
        print(n,'présents',len(present),'/',len(expected),flush=True)
        if mode=='absent': need(not present,'collision future; pas de réimport aveugle')
        if mode=='present': need(present==expected and all(refs[r] for r in expected),'cache node incomplet ou plateforme différente')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('mode',choices=['plan','import','verify']); a=p.parse_args()
    base=Path(__file__).resolve().parent; root=Path.home()/'cloudshop-lab'; guard(base)
    lock=json.loads((root/'cache/versions.lock.json').read_text()); wanted=select(lock)
    for e in lock:
        info=json.loads(run('docker','image','inspect',e['ref']))[0]
        need(info['Id']==e['id'] and info['Architecture']=='amd64','golden différent: '+e['ref'])
    for e in wanted: print('FUTURE_IMAGE',e['ref'])
    if a.mode=='verify': audit(wanted,'present'); print('FUTURE_TAGS_AMD64_OK=39; pas preuve digest node'); return
    audit(wanted,'absent')
    need(shutil.disk_usage(root).free>=30*1024**3 and shutil.disk_usage('/').free>=30*1024**3,'marge disque <30 GiB')
    docker_root=Path(run('docker','info','--format','{{.DockerRootDir}}'))
    need(docker_root.is_absolute() and shutil.disk_usage(docker_root).free>=30*1024**3,'marge DockerRootDir non prouvée')
    if a.mode=='plan': print('FUTURE_CACHE_PLAN_OK; aucun import'); return
    need(input('PREP autorisée et chronométrée ? Saisir IMPORTER CACHE FUTUR : ')=='IMPORTER CACHE FUTUR','annulé')
    guard(base); audit(wanted,'absent'); start=time.monotonic()
    with tempfile.TemporaryDirectory(prefix='.cloudshop-future-',dir=root.parent) as tmp:
        archive=Path(tmp)/'runtime.tar'
        subprocess.run(['docker','image','save','--platform','linux/amd64','-o',str(archive),*[e['ref'] for e in wanted]],check=True,timeout=600)
        for n in NODES:
            guard(base)
            need(not ({canonical(e['ref']) for e in wanted} & node_refs(n).keys()),'collision node avant import')
            t=time.monotonic()
            with archive.open('rb') as f: subprocess.run(['docker','exec','-i','k3d-cloudshop-k8s-'+n,'ctr','-n','k8s.io','images','import','--platform','linux/amd64','-'],stdin=f,check=True,timeout=600)
            print('IMPORT_SECONDS',n,round(time.monotonic()-t,3),flush=True)
    audit(wanted,'present')
    print('FUTURE_TAGS_AMD64_OK=39; total_seconds=',round(time.monotonic()-start,3),'; pas preuve digest node')

if __name__=='__main__':
    try: main()
    except (ValueError,OSError,KeyError,TypeError,subprocess.SubprocessError) as e: raise SystemExit('STOP: '+str(e)+' ; aucun retry/reset automatique')
