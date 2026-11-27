#!/usr/bin/env bash
# CLASS J1-PM-02: read-only, on the dedicated Ambient IT Ubuntu VM ONLY.
set -euo pipefail
export LC_ALL=C
stop() { echo "STOP: $*" >&2; exit 1; }
. /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 ]] || stop "VM Ubuntu 24.04 attendue"
[[ "$(dpkg --print-architecture)" == amd64 && "$(systemd-detect-virt)" == kvm ]] || stop "VM KVM amd64 attendue"
[[ "$(nproc)" -ge 6 && "$(id -u)" -ne 0 ]] || stop "VM de formation / session utilisateur attendue"
[[ -z "${DOCKER_HOST:-}" && -z "${DOCKER_CONTEXT:-}" ]] || stop "Docker distant ou contexte forcé"
[[ "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" == unix:///var/run/docker.sock ]] || stop "Docker local attendu"
[[ "$(docker version --format '{{.Server.Version}}')" == 29.10.0 ]] || stop "Version Docker différente"
version=$(k3d version)
printf '%s\n' "$version"
grep -q '^k3d version v5\.9\.0$' <<< "$version" || stop "Version k3d différente"
kubectl version --client
clusters=$(k3d cluster list --no-headers)
[[ -z "$clusters" ]] || stop "Cluster déjà présent : aucune suppression"
[[ -z "${KUBECONFIG:-}" ]] || stop "Utiliser un shell dédié sans KUBECONFIG hérité"
[[ ! -e "$HOME/.cloudshop-kubeconfig" && ! -L "$HOME/.cloudshop-kubeconfig" ]] || stop "Kubeconfig dédié déjà présent"
[[ -z "$(ss -lntH 'sport = :16443')" ]] || stop "Port API occupé"
awk '/^MemAvailable:/ {exit !($2 >= 6*1024*1024)}' /proc/meminfo || stop "RAM disponible < 6 GiB"
[[ "$(df -Pk "$HOME" | awk 'NR==2 {print $4}')" -ge 31457280 ]] || stop "Disque disponible < 30 GiB"
docker image inspect rancher/k3s:v1.35.5-k3s1 --format '{{.Architecture}}' | grep -qx amd64 || stop "Image K3s locale absente ou architecture différente"
[[ -f cluster.yaml && ! -L cluster.yaml ]] || stop "Se placer dans le dossier du TP"
# Morning containers are expected, not deleted or stopped.
docker ps
free -h
df -h /
echo CLASS_CLUSTER_PREFLIGHT_OK
