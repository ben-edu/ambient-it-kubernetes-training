#!/usr/bin/env python3
"""Rebuild identical C03 stored ZIP on trusted repository workstation, no VM."""
import argparse, binascii, hashlib, json, struct, subprocess
from pathlib import Path
def sha(x): return hashlib.sha256(x).hexdigest()
def git_blob(x): return hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
def stored_zip(files):
    local=bytearray(); central=bytearray(); date=((2026-1980)<<9)|(11<<5)|28
    for name,data in files:
        n=name.encode('utf-8'); crc=binascii.crc32(data)&0xffffffff; off=len(local)
        local.extend(struct.pack('<I5H3I2H',0x04034b50,20,0x800,0,0,date,crc,len(data),len(data),len(n),0)+n+data)
        central.extend(struct.pack('<I6H3I5H2I',0x02014b50,0x0314,20,0x800,0,0,date,crc,len(data),len(data),len(n),0,0,0,0,0o100644<<16,off)+n)
    return bytes(local+central+struct.pack('<I4H2IH',0x06054b50,0,0,len(files),len(files),len(central),len(local),0))
def main():
    p=argparse.ArgumentParser(); p.add_argument('output',type=Path); a=p.parse_args()
    base=Path(__file__).resolve().parents[1]/'delivery/lab-pack'
    manifest=(base/'MANIFEST.json').read_bytes(); m=json.loads(manifest)
    readme=(base/'README_FR.md').read_bytes()
    if sha(readme)!=m['readme_sha256']: raise SystemExit('STOP README')
    files=[('MANIFEST.json',manifest),('README_FR.md',readme)]
    for e in m['files']:
        data=subprocess.check_output(['git','-C',str(base.parent.parent),'cat-file','blob',e['git_blob_sha1']],timeout=30)
        if sha(data)!=e['sha256'] or len(data)!=e['size'] or git_blob(data)!=e['git_blob_sha1']: raise SystemExit('STOP '+e['path'])
        files.append((e['path'],data))
    z=stored_zip(files)
    expected=(base/'SHA256SUMS').read_text().splitlines()[0].split()[0]
    if sha(z)!=expected: raise SystemExit('STOP ZIP différent; ne pas publier')
    with a.output.open('xb') as f: f.write(z)
    print('REBUILT',len(files),sha(z))
if __name__=='__main__': main()
