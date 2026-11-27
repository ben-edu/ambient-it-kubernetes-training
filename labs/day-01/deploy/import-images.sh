#!/usr/bin/env bash
# CLASS J1-PM-04 — only on the dedicated Ubuntu DaaS lab.
set -euo pipefail
export LC_ALL=C
stop() { echo "STOP: $*" >&2; exit 1; }
. /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 && "$(nproc)" -ge 6 && "$(id -u)" -ne 0 ]] || stop "VM de formation attendue"
[[ "$(systemd-detect-virt)" == kvm && "$(dpkg --print-architecture)" == amd64 ]] || stop "VM KVM amd64 attendue"
[[ -z "${DOCKER_HOST:-}" && -z "${DOCKER_CONTEXT:-}" ]] || stop "Docker distant ou contexte forcé"
[[ "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" == unix:///var/run/docker.sock ]] || stop "Docker local attendu"
[[ "${KUBECONFIG:-}" == "$HOME/.cloudshop-kubeconfig" ]] || stop "Kubeconfig dédié attendu"
[[ "$(kubectl config current-context)" == k3d-cloudshop-k8s ]] || stop "Contexte inattendu"
[[ "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" == https://127.0.0.1:16443 ]] || stop "API inattendue"
[[ "$(k3d cluster list --no-headers | awk '{print $1}')" == cloudshop-k8s ]] || stop "Cluster inattendu"
[[ "$(kubectl get nodes -o name | sort)" == "$(printf '%s\n' node/k3d-cloudshop-k8s-agent-0 node/k3d-cloudshop-k8s-agent-1 node/k3d-cloudshop-k8s-server-0)" ]] || stop "Nœuds inattendus"
kubectl wait --for=condition=Ready nodes --all --timeout=90s
[[ -z "$(kubectl get namespace cloudshop --ignore-not-found -o name)" ]] || stop "Namespace cloudshop existe déjà"
[[ "$(df -Pk "$HOME" | awk 'NR==2 {print $4}')" -ge 10485760 ]] || stop "Disque disponible < 10 GiB"
root="$HOME/cloudshop-lab"
python3 - "$root/cache/versions.lock.json" <<'PY'
import json,subprocess,sys
entries=json.load(open(sys.argv[1]))
for ref in ("cloudshop-catalogue:1.0","cloudshop-commandes:1.0"):
    matches=[e for e in entries if e["ref"]==ref]
    if len(matches)!=1: raise SystemExit("STOP: lock entry absent/ambiguous: "+ref)
    obj=json.loads(subprocess.check_output(["docker","image","inspect",ref]))[0]
    if obj["Id"]!=matches[0]["id"] or obj["Architecture"]!="amd64":
        raise SystemExit("STOP: image source differs from golden lock: "+ref)
    print("SOURCE_OK",ref,obj["Id"],flush=True)
PY
# Same grouped amd64 archive method used in ENV03-04a.
# Store only the two workload images; no change to Docker AM containers.
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
time docker image save --platform linux/amd64 -o "$tmp/images.tar" cloudshop-catalogue:1.0 cloudshop-commandes:1.0
for node in server-0 agent-0 agent-1; do
  name="k3d-cloudshop-k8s-$node"
  echo "IMPORT $name"
  time docker exec -i "$name" ctr -n k8s.io images import --platform linux/amd64 - < "$tmp/images.tar"
  refs=$(docker exec "$name" ctr -n k8s.io images ls -q)
  for ref in docker.io/library/cloudshop-catalogue:1.0 docker.io/library/cloudshop-commandes:1.0; do
    grep -Fxq "$ref" <<< "$refs" || stop "Référence absente sur $name: $ref"
    echo "NODE_IMAGE_OK $name $ref"
  done
done
echo CLASS_IMAGES_IMPORTED
