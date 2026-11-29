#!/usr/bin/env python3
"""Run exact C02 scripts with fake commands, temporary HOME and no daemon/network.
Run from a trusted checkout: python3 tests/test_c02_mocks.py labs/day-01/morning
No production commands are called. No real sudo/openssl/curl/Docker are invoked.
"""
import hashlib, json, os, subprocess, sys, tempfile, time
from pathlib import Path

REFS = ['cloudshop-monolith:1.0','cloudshop-catalogue:1.0','cloudshop-commandes:1.0','cloudshop-commandes:1.1','registry:3','python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df']
PINS={'am.sh':'bd61656ffac3199aeb1851180c93c7192879c1a5','registry.sh':'dd4778bc51889baa02a68eed1e5b87ab63c0bd0b'}
ID='sha256:'+'1'*64
ENV_SCRIPT='''function .() { if [[ "$1" == /etc/os-release ]]; then ID=ubuntu; VERSION_ID=24.04; else builtin . "$@"; fi; }\n'''
MOCK=r'''#!/bin/bash
set -eu
cmd=${0##*/}; scenario=${SCENARIO:-ok}
printf '%s %s\n' "$cmd" "$*" >> "$MOCK_LOG"
case "$cmd" in
  dpkg) echo amd64;; systemd-detect-virt) echo kvm;; nproc) echo 8;; id) echo 1000;;
  stat) [[ $(/usr/bin/stat -c '%a' "${@: -1}") == 700 ]] && echo 1000:700;;
  k3d) [[ "$scenario" != k3d_error ]] || exit 5; if [[ "$scenario" == cluster ]]; then echo cluster; fi;;
  ss) [[ "$scenario" != ss_error ]] || exit 5; if [[ "$scenario" == port ]]; then echo LISTEN; fi;;
  cmp) [[ "$scenario" != ca_mismatch ]];;
  openssl) [[ "$scenario" != prep_openssl_error && "$scenario" != cert_error ]];;
  htpasswd) exit 97;;
  sudo) if [[ "$scenario" == prep_openssl_error && "$*" == -v ]]; then exit 0; fi; exit 97;;
  curl)
    [[ "$scenario" != curl_error ]] || exit 5
    body=''; auth=no; url=${@: -1}
    while (($#)); do case "$1" in -o) body=$2; shift;; --user) auth=yes; shift;; esac; shift; done
    [[ "$body" == "$HOME/.cloudshop-registry/.response."* && "$url" == https://127.0.0.1:15000/* ]] || exit 96
    case "$url" in
      */_catalog*) if [[ "$scenario" == nonempty ]]; then echo '{"repositories":["test"]}' > "$body"; else echo '{"repositories":[]}' > "$body"; fi; echo 200;;
      */manifests/*) if [[ "$scenario" == remote_collision ]]; then echo '{}' > "$body"; echo 200; elif [[ "$scenario" == bad_404 ]]; then echo '{"errors":[{"code":"DENIED"}]}' > "$body"; echo 404; else echo '{"errors":[{"code":"MANIFEST_UNKNOWN"}]}' > "$body"; echo 404; fi;;
      */v2/) echo '{}' > "$body"; if [[ "$auth" == yes ]]; then if [[ "$scenario" == auth_failure ]]; then echo 401; else echo 200; fi; else if [[ "$scenario" == no_auth ]]; then echo 200; else echo 401; fi; fi;;
      *) exit 96;;
    esac;;
  docker)
    id="sha256:$(printf '1%.0s' {1..64})"
    case "$1 $2" in
      'context show') echo default;;
      'context inspect') if [[ "$scenario" == remote_docker ]]; then echo tcp://example.invalid; else echo unix:///var/run/docker.sock; fi;;
      'version --format') echo 29.10.0;;
      'image inspect')
        [[ "$scenario" != inspect_error ]] || exit 5
        if [[ "$3" == --format ]]; then echo "$id"; else if [[ "$scenario" == bad_lock ]]; then echo '[{"Id":"bad","Architecture":"amd64"}]'; else printf '[{"Id":"%s","Architecture":"amd64"}]\n' "$id"; fi; fi;;
      'image ls') [[ "$scenario" != image_ls_error ]] || exit 5; case "$scenario" in tag_collision) echo cloudshop-catalogue:class-1.0;; registry_tag_collision) echo 127.0.0.1:15000/lab01/cloudshop-monolith:1.0;; esac;;
      'ps -a'|'ps -aq') [[ "$scenario" != ps_error ]] || exit 5; if [[ "$scenario" == unexpected_container ]]; then echo other; fi;;
      'volume ls') [[ "$scenario" != volume_error ]] || exit 5; if [[ "$scenario" == volume ]]; then echo other; fi;;
      'network ls') [[ "$scenario" != network_error ]] || exit 5; if [[ "$scenario" == network ]]; then echo cloudshop-lab; fi;;
      'tag cloudshop-catalogue:1.0'|'tag cloudshop-commandes:1.0'|'tag cloudshop-commandes:1.1') [[ "$scenario" != tag_error ]] || exit 5; [[ "$3" == cloudshop-*:class-* ]];;
      'inspect --type') case "$5" in
        '{{.Id}}') if [[ "$scenario" == identity_error ]]; then echo wrong; else echo fixture-container; fi;;
        '{{.State.Running}} {{.Image}} {{index .Config.Labels "training.cloudshop.role"}}') echo "true $id registry";;
        '{{json .HostConfig.PortBindings}}') if [[ "$scenario" == exposure_error ]]; then echo '{"5000/tcp":[{"HostIp":"0.0.0.0","HostPort":"15000"}]}'; else echo '{"5000/tcp":[{"HostIp":"127.0.0.1","HostPort":"15000"}]}'; fi;;
        *) exit 96;; esac;;
      *) exit 96;;
    esac;;
  *) exit 96;;
esac
'''
# Case = script, mode, scenario, input, expected marker or None for expected refusal, expected mock tag calls.
CASES=[
 ('am','lock','ok','', 'AM_GUARD_OK lock',0),('am','start','ok','','AM_GUARD_OK start',0),
 ('am','start','k3d_error','',None,0),('am','start','cluster','',None,0),('am','start','remote_docker','',None,0),
 ('am','start','inspect_error','',None,0),('am','start','bad_lock','',None,0),('am','start','image_ls_error','',None,0),
 ('am','start','tag_collision','',None,0),('am','start','ps_error','',None,0),('am','start','unexpected_container','',None,0),
 ('am','start','network_error','',None,0),('am','start','network','',None,0),('am','start','port','',None,0),('am','start','ss_error','',None,0),
 ('am','fallback-catalogue','ok','NO\n',None,0),('am','fallback-catalogue','tag_collision','FALLBACK NON BUILD\n',None,0),
 ('am','fallback-catalogue','ok','FALLBACK NON BUILD\n','NON_BUILD_FALLBACK cloudshop-catalogue:class-1.0',1),
 ('am','fallback-catalogue','tag_error','FALLBACK NON BUILD\n',None,1),
 ('registry','preflight','ok','','REGISTRY_PREFLIGHT_OK',0),('registry','preflight','ps_error','',None,0),
 ('registry','preflight','volume_error','',None,0),('registry','preflight','volume','',None,0),('registry','preflight','port','',None,0),
 ('registry','preflight','ss_error','',None,0),('registry','preflight','registry_tag_collision','',None,0),
 ('registry','create','ok','NO\n',None,0),('registry','create','ok','CREER REGISTRE\n',None,0),
 ('registry','create','prep_openssl_error','CREER REGISTRE\n',None,0),
 ('registry','verify','ok','','REGISTRY_EMPTY_TLS_AUTH_OK',0),('registry','verify','identity_error','',None,0),
 ('registry','verify','exposure_error','',None,0),('registry','verify','ca_mismatch','',None,0),('registry','verify','cert_error','',None,0),
 ('registry','verify','curl_error','',None,0),('registry','verify','no_auth','',None,0),('registry','verify','auth_failure','',None,0),('registry','verify','nonempty','',None,0),
 ('registry','target-monolith','ok','','REGISTRY_TARGET_FREE lab01/cloudshop-monolith:1.0',0),
 ('registry','target-commandes','ok','','REGISTRY_TARGET_FREE lab01/cloudshop-commandes:class-1.1',0),
 ('registry','target-monolith','registry_tag_collision','',None,0),('registry','target-monolith','remote_collision','',None,0),('registry','target-monolith','bad_404','',None,0),
]

def gitblob(p):
    b=p.read_bytes();return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()

def main():
    src=Path(sys.argv[1]).resolve(); assert all(gitblob(src/n)==h for n,h in PINS.items()),'C02 pins differ'
    # The source reads these absolute paths; never change them. Refuse non-empty host Docker trust.
    assert not any(p.exists() or p.is_symlink() for p in (Path('/etc/docker/certs.d/127.0.0.1:15000'),)), 'use clean offline test host'
    assert not any(p.is_symlink() for p in (Path('/etc/docker'),Path('/etc/docker/certs.d'))), 'unsafe host symlink'
    start=time.monotonic(); failures=[]
    with tempfile.TemporaryDirectory(prefix='c02-mock-') as td:
        base=Path(td); mocks=base/'bin';mocks.mkdir();f=mocks/'mock';f.write_text(MOCK);f.chmod(0o700)
        for n in ('dpkg','systemd-detect-virt','nproc','id','stat','k3d','ss','cmp','openssl','htpasswd','sudo','curl','docker'):(mocks/n).symlink_to(f)
        hook=base/'bash_env';hook.write_text(ENV_SCRIPT)
        for i,(script,mode,scenario,answer,marker,tags) in enumerate(CASES,1):
            home=base/str(i);home.mkdir();cache=home/'cloudshop-lab/cache';cache.mkdir(parents=True);lock=cache/'versions.lock.json';lock.write_text(json.dumps([{'ref':r,'id':ID,'architecture':'amd64'} for r in REFS]));before=lock.read_bytes()
            if mode in ('verify','target-monolith','target-commandes'):
                d=home/'.cloudshop-registry';d.mkdir(mode=0o700);(d/'container.id').write_text('fixture-container\n')
            log=home/'mock.log';env={'PATH':str(mocks)+':'+os.defpath+':'+str(Path(sys.executable).parent),'HOME':str(home),'BASH_ENV':str(hook),'SCENARIO':scenario,'MOCK_LOG':str(log),'LC_ALL':'C'}
            try:
                p=subprocess.run(['/bin/bash',str(src/(script+'.sh')),mode],input=answer,text=True,capture_output=True,env=env,timeout=15)
                lines=log.read_text().splitlines(); tag_calls=sum(x.startswith('docker tag ') for x in lines)
                forbidden=any(x.startswith(('docker run ','docker volume create','sudo install','htpasswd ')) for x in lines)
                ok=(p.returncode==0 and marker in p.stdout if marker else p.returncode!=0 and 'REGISTRY_CREATED' not in p.stdout and 'AM_GUARD_OK '+mode not in p.stdout) and tag_calls==tags and not forbidden and lock.read_bytes()==before
                ok=ok and not list(home.glob('.cloudshop-registry/.response.*'))
                if not ok: failures.append((i,p.returncode,p.stdout,p.stderr,lines))
                print(f'{"PASS" if ok else "FAIL"} {i:02} {script}/{mode}/{scenario} rc={p.returncode} fake_tag_calls={tag_calls}')
            except subprocess.TimeoutExpired: failures.append((i,'TIMEOUT'));print(f'FAIL {i:02} TIMEOUT')
    print(f'C02_MOCK_CASES={len(CASES)-len(failures)}/{len(CASES)} elapsed_s={time.monotonic()-start:.3f}')
    for failure in failures: print(failure)
    return bool(failures)
if __name__=='__main__': sys.exit(main())
