#!/usr/bin/env python3
"""C05a offline verification of C03. No Docker, kubectl, install or network."""
import argparse
import hashlib
import types
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile
from collections import Counter
from unittest.mock import patch

import yaml

ZIP_SHA='b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa'
INSTALL_SHA='6eaff1cbe2a8885ec0b6654688a7bd965924ae63d6f92e18202ef27661355005'
EXPECTED={'.sh':34,'.py':27,'.yaml':27,'.md':25}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def gitblob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()


def load_installer(path):
    need(path.is_file() and not path.is_symlink(),'installer type differs')
    data=path.read_bytes()
    need(sha(data)==INSTALL_SHA,'installer pin differs')
    mod=types.ModuleType('c03_pinned_installer')
    exec(compile(data,str(path),'exec',dont_inherit=True),mod.__dict__)
    return mod


def check_sources(root, files):
    counts=Counter(); errors=[]
    for name in sorted(files):
        path=root/name; ext=path.suffix
        counts[ext]+=1
        try:
            if ext=='.sh':
                env={'PATH':os.defpath,'LC_ALL':'C','BASH_ENV':'','ENV':''}
                p=subprocess.run(['/bin/bash','--noprofile','--norc','-n',str(path)],capture_output=True,text=True,timeout=10,env=env)
                need(p.returncode==0,p.stderr.strip() or f'bash rc={p.returncode}')
            elif ext=='.py':
                compile(path.read_bytes(),str(path),'exec',dont_inherit=True)
            elif ext in ('.yaml','.yml'):
                list(yaml.safe_load_all(path.read_text(encoding='utf-8')))
        except (ValueError,SyntaxError,yaml.YAMLError,OSError,subprocess.TimeoutExpired) as e:
            errors.append((name,str(e)))
    return dict(counts),errors


def check_stage(mod, base, manifest, files, readme):
    # Uses exact extracted lab payload; seven cache files and IDs are synthetic.
    root=base/'initial-fixture'; root.mkdir()
    initial=manifest['initial_files']
    for e in initial:
        path=root/e['path']; path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(files[e['path']])
    (root/'README.md').write_text('SYNTHETIC INITIAL\n')
    (root/'SOURCE_BLOBS.json').write_text(json.dumps(initial))
    (root/'cache').mkdir()
    for name in mod.CACHE: (root/'cache'/name).write_text('SYNTHETIC '+name+'\n')
    lock=[{'ref':f'fixture/image:{i}','id':'sha256:'+f'{i:064x}','architecture':'amd64'} for i in range(19)]
    (root/'cache/versions.lock.json').write_text(json.dumps(lock))
    pins={name:sha((root/'cache'/name).read_bytes()) for name in mod.PINS}
    with patch.object(mod,'PINS',pins):
        before,_=mod.validate_initial(root,manifest)
        stage=base/'staged-fixture'; after=mod.stage_tree(root,stage,manifest,files,readme,before)
        need(len(before)==27 and len(after)==len(files)+11,'fixture inventory count')
        need(mod.inventory(root)==before and all(after[k]==v for k,v in before.items()),'original or cache changed')
        need(all((stage/k).read_bytes()==v for k,v in files.items()),'staged payload differs')
    return len(before),len(after)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive',type=Path); p.add_argument('installer',type=Path)
    p.add_argument('--checkout',type=Path,help='optional trusted local repository root, not DaaS')
    a=p.parse_args()
    need(a.archive.is_file() and not a.archive.is_symlink() and a.archive.stat().st_size==348500,'archive size/type differs')
    data=a.archive.read_bytes()
    need(len(data)==348500 and sha(data)==ZIP_SHA,'archive pin differs')
    mod=load_installer(a.installer)
    with tempfile.TemporaryDirectory(prefix='c05a-offline-') as td:
        base=Path(td); root=base/'extracted'; root.mkdir()
        archive=base/'verified.zip'; archive.write_bytes(data)
        manifest,files,readme=mod.verify_pack(archive,ZIP_SHA)
        need(len(files)==119 and len(manifest['initial_files'])==18,'payload counts differ')
        with zipfile.ZipFile(archive) as z:
            need(len(z.infolist())==121 and z.testzip() is None,'ZIP CRC/count differs')
            for i in z.infolist():
                # Installer has already validated names, modes, limits and payload hashes.
                path=root/i.filename; path.parent.mkdir(parents=True,exist_ok=True)
                with path.open('xb') as f: f.write(z.read(i))
        for e in manifest['files']:
            data=(root/e['path']).read_bytes()
            need(data==files[e['path']] and sha(data)==e['sha256'] and gitblob(data)==e['git_blob_sha1'],'extracted hash differs: '+e['path'])
            if a.checkout is not None:
                need((a.checkout/e['path']).read_bytes()==data,'checkout differs: '+e['path'])
        need(sha((root/'README_FR.md').read_bytes())==manifest['readme_sha256'],'readme extraction differs')
        need(json.loads((root/'MANIFEST.json').read_bytes())==manifest,'manifest extraction differs')
        print('C03_REAL_ZIP_EXTRACTED=121; LAB_FILES_HASH_MATCH=119; INITIAL_BLOBS_MATCH=18')
        counts,errors=check_sources(root,files)
        print('SOURCE_COUNTS',json.dumps(counts,sort_keys=True),'PyYAML',yaml.__version__)
        for name,error in errors: print('STATIC_ERROR',name,error)
        need(all(counts.get(k)==v for k,v in EXPECTED.items()) and not errors,'static checks failed')
        print('STATIC_OK bash=34 python=27 yaml=27; syntax/parse only')
        before,after=check_stage(mod,base,manifest,files,readme)
        need((before,after)==(27,130),'stage counts differ')
        print('STAGE_FIXTURE_OK 27->130; real lab payload / SYNTHETIC cache; original unchanged')
        if a.checkout is not None: print('CHECKOUT_MATCH=119')
    print('C05A_OFFLINE_CHECKS_OK; no lab runtime, no VM, no installation')


if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError,KeyError,TypeError,zipfile.BadZipFile,subprocess.SubprocessError) as e:
        raise SystemExit('STOP: '+str(e))
