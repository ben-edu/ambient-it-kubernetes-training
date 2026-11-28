#!/usr/bin/env python3
"""C03 offline pack verifier and guarded additive migration. Never runs a lab."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import tempfile
import zipfile
from datetime import datetime, timezone

SOURCE = '62748a12d3e40640dc16f1ddfac30ad8982557ed'
PINS = {'argocd-v3.6.3.yaml': '22b404352546b3bd000cd8354de793e8ca748fc8f3b2798cefe397dc4cafef27', 'cert-manager-v1.21.3.yaml': 'c04a51295adda2b1a775146751f973e787190778c7f35180861d9678876e5c74', 'opentelemetry-operator-v0.162.0.yaml': 'f3c325ea93b72f696b1682aba460b2c7bb9f8ea601b5510073c62dcb824669bb'}
CACHE = set(PINS) | {'manifests.sha256', 'upstream-images.txt', 'app-images.txt', 'versions.lock.json'}

def need(ok, message):
    if not ok:
        raise ValueError(message)

def sha(data): return hashlib.sha256(data).hexdigest()
def blob(data): return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
def exists(p): return p.exists() or p.is_symlink()
def path_ok(s):
    p = PurePosixPath(s)
    return bool(re.fullmatch(r'labs/[A-Za-z0-9._/-]+', s)) and p.as_posix() == s and all(x not in ('..', '.', '.git') and (not x.startswith('.') or x == '.dockerignore') for x in p.parts)

def verify_pack(path, expected):
    need(not path.is_symlink() and path.is_file(), 'archive non régulière')
    need(path.stat().st_size <= 4_000_000, 'archive trop grande')
    raw = path.read_bytes()
    need(re.fullmatch(r'[0-9a-f]{64}', expected) and sha(raw) == expected, 'SHA256 archive différent')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        infos = z.infolist(); names = [i.filename for i in infos]
        need(len(names) == len(set(names)) and len(names) <= 150, 'doublons/nombre ZIP')
        need(sum(i.file_size for i in infos) <= 4_000_000, 'taille décompressée')
        for i in infos:
            mode = (i.external_attr >> 16) & 0xffff
            need(not i.is_dir() and stat.S_ISREG(mode) and not (i.flag_bits & 1), 'membre ZIP non régulier/chiffré')
            need(i.filename in ('MANIFEST.json', 'README_FR.md') or path_ok(i.filename), 'chemin ZIP interdit')
        need({'MANIFEST.json','README_FR.md'} <= set(names), 'métadonnées absentes')
        manifest = json.loads(z.read('MANIFEST.json'))
        need(manifest['schema'] == 1 and manifest['source_commit'] == SOURCE, 'révision inattendue')
        entries = manifest['files']; paths = [e['path'] for e in entries]
        need(len(paths) == len(set(paths)) and set(paths) == set(names)-{'MANIFEST.json','README_FR.md'}, 'allowlist ZIP différente')
        files = {}
        for e in entries:
            data = z.read(e['path'])
            need(path_ok(e['path']) and len(data) == e['size'] and sha(data) == e['sha256'] and blob(data) == e['git_blob_sha1'], 'empreinte fichier différente: '+e['path'])
            files[e['path']] = data
        initial = manifest['initial_files']
        need(len(initial) == 18 and len({e['path'] for e in initial}) == 18, 'lot initial incorrect')
        for e in initial:
            need(e['path'] in files and blob(files[e['path']]) == e['sha'], 'source initiale différente')
        readme = z.read('README_FR.md'); need(sha(readme) == manifest['readme_sha256'], 'README différent')
        return manifest, files, readme

def inventory(root):
    need(root.is_dir() and not root.is_symlink(), 'racine non régulière')
    result = {}
    for p in root.rglob('*'):
        mode = p.lstat().st_mode
        need(not stat.S_ISLNK(mode), 'symlink interdit: '+str(p.relative_to(root)))
        if stat.S_ISDIR(mode): continue
        need(stat.S_ISREG(mode) and p.stat().st_nlink == 1, 'fichier non régulier ou hardlink')
        result[p.relative_to(root).as_posix()] = sha(p.read_bytes())
    return result

def validate_initial(root, manifest):
    inv = inventory(root); initial = manifest['initial_files']
    expected = {'README.md','SOURCE_BLOBS.json'} | {'cache/'+x for x in CACHE} | {e['path'] for e in initial}
    need(set(inv) == expected and len(inv) == 27, 'lot initial différent: aucun écrasement')
    need(json.loads((root/'SOURCE_BLOBS.json').read_text()) == initial, 'SOURCE_BLOBS initial différent')
    for e in initial: need(blob((root/e['path']).read_bytes()) == e['sha'], 'blob initial différent: '+e['path'])
    for n,h in PINS.items(): need(inv['cache/'+n] == h, 'manifeste public différent: '+n)
    lock = json.loads((root/'cache/versions.lock.json').read_text())
    refs = [e['ref'] for e in lock]
    need(len(lock)==19 and len(set(refs))==19, 'lock 19 références uniques attendu')
    for e in lock:
        need(re.fullmatch(r'[A-Za-z0-9._:/@-]+',e['ref']) and not e['ref'].startswith('-') and re.fullmatch(r'sha256:[0-9a-f]{64}',e['id']) and e['architecture']=='amd64', 'entrée lock invalide')
    return inv,lock

def stage_tree(root, stage, manifest, files, readme, original):
    need(not exists(stage), 'staging existe')
    shutil.copytree(root,stage,symlinks=True)
    need(inventory(stage)==original, 'copie initiale différente')
    for name,data in files.items():
        p=stage/name
        if exists(p):
            need(p.is_file() and not p.is_symlink() and p.read_bytes()==data, 'collision: '+name)
        else:
            p.parent.mkdir(parents=True,exist_ok=True)
            with p.open('xb') as f: f.write(data)
    meta=json.dumps(manifest,ensure_ascii=False,indent=2).encode()+b'\n'
    for name,data in [('C03_MANIFEST.json',meta),('C03_README_FR.md',readme)]:
        with (stage/name).open('xb') as f: f.write(data)
    wanted=dict(original); wanted.update({p:sha(b) for p,b in files.items()}); wanted.update({'C03_MANIFEST.json':sha(meta),'C03_README_FR.md':sha(readme)})
    need(inventory(stage)==wanted,'staging différent')
    return wanted

def run(*args): return subprocess.check_output(args,text=True,timeout=30).strip()
def guard(home, lock):
    release=dict(x.split('=',1) for x in Path('/etc/os-release').read_text().splitlines() if '=' in x)
    need(release.get('ID','').strip('"')=='ubuntu' and release.get('VERSION_ID','').strip('"')=='24.04','Ubuntu 24.04 attendu')
    need(os.getuid()!=0 and run('dpkg','--print-architecture')=='amd64' and run('systemd-detect-virt')=='kvm' and int(run('nproc'))>=6,'VM dédiée attendue')
    need(not any(os.environ.get(k) for k in ('DOCKER_HOST','DOCKER_CONTEXT','KUBECONFIG')), 'contexte hérité interdit')
    need(run('docker','context','inspect',run('docker','context','show'),'--format','{{.Endpoints.docker.Host}}')=='unix:///var/run/docker.sock','daemon distant')
    need(run('docker','version','--format','{{.Server.Version}}')=='29.10.0','Docker version')
    need('k3d version v5.9.0' in run('k3d','version').splitlines(),'k3d version')
    need(json.loads(run('kubectl','version','--client','-o','json'))['clientVersion']['gitVersion']=='v1.36.6','kubectl version')
    need(not run('k3d','cluster','list','--no-headers') and not run('docker','ps','-aq') and not run('docker','volume','ls','-q'),'état non vide')
    for n in ('.cloudshop-kubeconfig','.cloudshop-daas-smoke-kubeconfig','.cloudshop-registry'):
        need(not exists(home/n),'état antérieur: '+n)
    need(not exists(Path('/etc/docker/certs.d/127.0.0.1:15000')),'CA registre déjà présente')
    need(not run('ss','-lntH','sport = :16443') and not run('ss','-lntH','sport = :15000'),'port occupé')
    for e in lock:
        image=json.loads(run('docker','image','inspect',e['ref']))[0]
        need(image['Id']==e['id'] and image['Architecture']=='amd64','image différente: '+e['ref'])
    need(shutil.disk_usage(home).free >= 30*1024**3,'disque disponible <30 GiB')
    for tool in ('bash','curl','git','openssl','sudo','ss'):
        need(shutil.which(tool), 'outil manquant: '+tool)
    run('python3','-c','import yaml')
    if not shutil.which('htpasswd'): print('PREP OPEN: htpasswd absent; aucun paquet installé')

def main():
    os.umask(0o077)
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('action',choices=['verify','plan','install']); ap.add_argument('archive',type=Path); ap.add_argument('sha256'); args=ap.parse_args()
    m,files,readme=verify_pack(args.archive,args.sha256)
    print('PACK_VERIFIED',len(files),'fichiers; aucun TP exécuté')
    if args.action=='verify': return
    home=Path.home(); root=home/'cloudshop-lab'; original,lock=validate_initial(root,m); guard(home,lock)
    print('INITIAL_PACK_MATCH=27; CACHE_IMAGES_MATCH=19; fichiers nouveaux=',len(files)-18)
    if args.action=='plan': return
    need(input('Snapshot fournisseur confirmé + autorisation ? Saisir INSTALLER C03 : ')=='INSTALLER C03','annulé')
    work=Path(tempfile.mkdtemp(prefix='.cloudshop-c03-',dir=home)); stage=work/'lab'
    backup=home/('cloudshop-lab-initial-C03-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
    moved=False
    try:
        wanted=stage_tree(root,stage,m,files,readme,original)
        need(validate_initial(root,m)[0]==original,'racine a changé'); guard(home,lock)
        need(not exists(backup),'backup existe'); root.rename(backup); moved=True
        try:
            need(not exists(root),'collision racine'); stage.rename(root)
            need(inventory(root)==wanted,'installation différente')
        except BaseException:
            if not exists(root): backup.rename(root); moved=False
            raise
        print('C03_FILES_INSTALLED',len(wanted),'fichiers; original préservé:',backup.name)
        print('Cache/lock inchangés; aucun cluster ni registre créé. Ne pas utiliser checkpoint initial check sur lot étendu.')
    finally:
        shutil.rmtree(work)
        if moved and not root.exists(): print('STOP: original conservé dans',backup.name)

if __name__=='__main__':
    try: main()
    except (ValueError,OSError,KeyError,TypeError,zipfile.BadZipFile,subprocess.SubprocessError) as e: raise SystemExit('STOP: '+str(e))
