#!/usr/bin/env bash
# ENV03-04b — ONLY the disposable DaaS smoke cluster cloudshop-k8s.
# Never run on ENV-01 or production. This deletes the temporary DB/PVC data.
set -euo pipefail
export LC_ALL=C
umask 077
. /etc/os-release
test "$ID" = ubuntu
test "$VERSION_ID" = 24.04
test "$(dpkg --print-architecture)" = amd64
test "$(systemd-detect-virt)" = kvm
test "$(nproc)" -ge 6
test "$(id -u)" -ne 0
test -z "${DOCKER_HOST:-}"
test "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" = unix:///var/run/docker.sock
test "$(docker version --format '{{.Server.Version}}')" = 29.10.0
root="$HOME/cloudshop-lab"
export KUBECONFIG="$HOME/.cloudshop-daas-smoke-kubeconfig"
test -f "$KUBECONFIG"
test ! -L "$KUBECONFIG"
test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = https://127.0.0.1:16443
test "$(k3d cluster list --no-headers | awk '{print $1}')" = cloudshop-k8s
test "$(kubectl get nodes -o name | sort)" = "$(printf '%s\n' node/k3d-cloudshop-k8s-agent-0 node/k3d-cloudshop-k8s-agent-1 node/k3d-cloudshop-k8s-server-0)"
if docker ps -a --format '{{.Names}}' | grep -v '^k3d-cloudshop-k8s-' | grep -q .; then
  echo 'STOP: unexpected Docker container; no deletion'
  exit 1
fi
verify_cache() {
  (cd "$root/cache"; sha256sum -c manifests.sha256)
  python3 - "$root" <<'PY'
import hashlib,json,subprocess,sys
from pathlib import Path
root=Path(sys.argv[1])
files=json.loads((root/"SOURCE_BLOBS.json").read_text())
assert len(files)==18
for f in files:
    b=(root/f["path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\x00"+b).hexdigest()==f["sha"],f["path"]
lock=json.loads((root/"cache/versions.lock.json").read_text())
assert len(lock)==19
for item in lock:
    obj=json.loads(subprocess.check_output(["docker","image","inspect",item["ref"]]))[0]
    assert obj["Id"]==item["id"] and obj["Architecture"]=="amd64",item["ref"]
print("LAB_FILES_VERIFIED=18")
print("IMAGES_VERIFIED=19")
PY
}
echo '=== BEFORE RESET ==='
verify_cache
kubectl get nodes
kubectl -n cloudshop-db get pvc
kubectl -n argocd get application cloudshop-gitops -o jsonpath='{.status.sync.revision} {.status.sync.status} {.status.health.status}{"\n"}'
docker ps -a --format '{{.Names}} {{.Status}}'
docker volume ls
if [ "${1:-}" != "--reset" ]; then
  echo 'READ_ONLY_PRECHECK_DONE. To delete ONLY the disposable smoke cluster and its data, pass --reset.'
  exit 0
fi
echo '=== DELETE DISPOSABLE CLUSTER ONLY ==='
k3d cluster delete cloudshop-k8s
rm -f -- "$KUBECONFIG"
echo '=== AFTER RESET ==='
test -z "$(k3d cluster list --no-headers)"
test -z "$(docker ps -aq)"
test -z "$(docker volume ls -q --filter name=k3d-cloudshop-k8s)"
test -z "$(docker network ls --format '{{.Name}}' | grep -x k3d-cloudshop-k8s || true)"
test ! -e "$KUBECONFIG"
test -z "$(ss -lntH 'sport = :16443')"
verify_cache
k3d cluster list
docker system df
docker volume ls
free -h
df -h /
echo DAAS_GOLDEN_RESET_PASS
echo 'Known smoke cluster and dedicated kubeconfig removed. Lab files and cached images preserved.'
