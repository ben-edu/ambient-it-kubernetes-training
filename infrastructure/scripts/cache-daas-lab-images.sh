#!/usr/bin/env bash
# ENV03-03 PREP — DaaS Ubuntu master. Images/files only; no cluster or containers.
set -euo pipefail
export LC_ALL=C
. /etc/os-release
test "$ID" = ubuntu
test "$VERSION_ID" = 24.04
test "$(dpkg --print-architecture)" = amd64
test "$(id -u)" -ne 0
test "$(docker version --format '{{.Server.Version}}')" = 29.10.0
test -z "$(docker ps -aq)"
test -z "$(k3d cluster list --no-headers)"
root="$HOME/cloudshop-lab"
test -f "$root/SOURCE_BLOBS.json"
test ! -e "$root/cache"
awk '/^MemAvailable:/ {exit !($2 >= 4*1024*1024)}' /proc/meminfo
test "$(df -Pk "$root" | awk 'NR==2 {print $4}')" -ge 20971520
python3 - "$root" <<'PY'
import hashlib,json,sys
from pathlib import Path
root=Path(sys.argv[1])
files=json.loads((root/"SOURCE_BLOBS.json").read_text())
assert len(files)==18
for f in files:
    data=(root/f["path"]).read_bytes()
    actual=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\x00"+data).hexdigest()
    assert actual==f["sha"],f["path"]
print("LAB_SOURCE_VERIFIED=18")
PY
for image in cloudshop-monolith:1.0 cloudshop-catalogue:1.0 cloudshop-commandes:1.0 cloudshop-commandes:1.1; do
  if docker image inspect "$image" >/dev/null 2>&1; then
    echo "STOP: existing app image $image"; exit 1
  fi
done
mkdir "$root/cache"
cd "$root/cache"
echo '=== PUBLIC MANIFESTS ==='
curl -fsSL --retry 2 --max-time 180 https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.3/manifests/install.yaml -o argocd-v3.6.3.yaml
curl -fsSL --retry 2 --max-time 180 https://github.com/cert-manager/cert-manager/releases/download/v1.21.3/cert-manager.yaml -o cert-manager-v1.21.3.yaml
curl -fsSL --retry 2 --max-time 180 https://github.com/open-telemetry/opentelemetry-operator/releases/download/v0.162.0/opentelemetry-operator.yaml -o opentelemetry-operator-v0.162.0.yaml
printf '%s\n' \
 'c04a51295adda2b1a775146751f973e787190778c7f35180861d9678876e5c74  cert-manager-v1.21.3.yaml' \
 'f3c325ea93b72f696b1682aba460b2c7bb9f8ea601b5510073c62dcb824669bb  opentelemetry-operator-v0.162.0.yaml' | sha256sum -c -
sha256sum ./*.yaml | tee manifests.sha256
# Extract explicit image keys (plain or quoted scalar), not arbitrary URLs in configs.
python3 - "$root" <<'PY' > upstream-images.txt
import re,sys
from pathlib import Path
root=Path(sys.argv[1])
refs={
 "python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df",
 "rancher/k3s:v1.35.5-k3s1","registry:3","postgres:17.12-bookworm"
}
paths=list((root/"cache").glob("*.yaml"))+list((root/"labs/day-03/observability").glob("*.yaml"))
for path in paths:
    found=[]
    for line in path.read_text().splitlines():
        m=re.match(r"^\s*(?:-\s+)?image:\s*(.*?)\s*$",line)
        if not m: continue
        value=m.group(1).split(" #",1)[0].strip().strip("\"'")
        if not re.fullmatch(r"[A-Za-z0-9._:/@-]+",value) or ":" not in value:
            raise SystemExit("Unrecognized image in "+path.name+": "+value)
        found.append(value)
    if not found: raise SystemExit("No explicit images in "+path.name)
    refs.update(found)
for ref in sorted(refs): print(ref)
PY
cat upstream-images.txt
echo '=== PULL AMD64 IMAGES ==='
while IFS= read -r image; do
  echo "PULL $image"
  time docker pull --platform linux/amd64 "$image"
  test "$(docker image inspect "$image" --format '{{.Architecture}}')" = amd64
  test "$(df -Pk "$root" | awk 'NR==2 {print $4}')" -ge 10485760
done < upstream-images.txt
echo '=== BUILD CLOUDSHOP ==='
cd "$root/labs/cloudshop"
time docker build --platform linux/amd64 --progress=plain -f Dockerfile.monolith -t cloudshop-monolith:1.0 .
time docker build --platform linux/amd64 --progress=plain -f Dockerfile.catalogue -t cloudshop-catalogue:1.0 .
time docker build --platform linux/amd64 --progress=plain -f Dockerfile.commandes -t cloudshop-commandes:1.0 .
time docker build --platform linux/amd64 --progress=plain -f Dockerfile.commandes --build-arg APP_VERSION=1.1 -t cloudshop-commandes:1.1 .
cd "$root/cache"
printf '%s\n' cloudshop-monolith:1.0 cloudshop-catalogue:1.0 cloudshop-commandes:1.0 cloudshop-commandes:1.1 > app-images.txt
python3 - <<'PY'
import json,subprocess
from pathlib import Path
refs=Path("upstream-images.txt").read_text().splitlines()+Path("app-images.txt").read_text().splitlines()
lock=[]
for ref in refs:
    obj=json.loads(subprocess.check_output(["docker","image","inspect",ref]))[0]
    assert obj["Architecture"]=="amd64",ref
    if ref.startswith("cloudshop-"): assert obj["Config"]["User"]=="10001:10001",ref
    lock.append({"ref":ref,"id":obj["Id"],"repoDigests":obj.get("RepoDigests") or [],"architecture":obj["Architecture"]})
    print("CACHED",ref,obj["Id"],flush=True)
Path("versions.lock.json").write_text(json.dumps(lock,indent=2)+"\n")
print("IMAGES_VERIFIED="+str(len(lock)))
PY
test -z "$(docker ps -aq)"
test -z "$(k3d cluster list --no-headers)"
docker system df
free -h
df -h /
echo DAAS_IMAGE_CACHE_PASS
