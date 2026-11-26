#!/usr/bin/env bash
# PREP — Ubuntu 24.04 amd64 DaaS master only. No cluster created.
set -euo pipefail
. /etc/os-release
test "$ID" = ubuntu
test "$VERSION_ID" = 24.04
test "$(dpkg --print-architecture)" = amd64
test "$(systemd-detect-virt)" = kvm
test "$(id -u)" -ne 0
test "$(nproc)" -ge 6
for c in docker k3d kubectl; do
  if command -v "$c" >/dev/null; then echo "STOP: $c already installed"; exit 1; fi
done
for p in docker.io docker-ce containerd containerd.io runc podman-docker; do
  if dpkg-query -W -f='${db:Status-Status}' "$p" 2>/dev/null | grep -qx installed; then
    echo "STOP: existing package $p"; exit 1
  fi
done
sudo -v
export LC_ALL=C
sudo apt-get update
sudo apt-get install -y --no-remove ca-certificates curl git jq openssl
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
curl -fsSL --retry 2 https://download.docker.com/linux/ubuntu/gpg -o docker.asc
sudo install -d -m 0755 /etc/apt/keyrings
test ! -e /etc/apt/sources.list.d/docker.sources
test ! -e /etc/apt/keyrings/docker.asc
sudo install -m 0644 docker.asc /etc/apt/keyrings/docker.asc
cat <<'SOURCES' | sudo tee /etc/apt/sources.list.d/docker.sources >/dev/null
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: noble
Components: stable
Architectures: amd64
Signed-By: /etc/apt/keyrings/docker.asc
SOURCES
sudo apt-get update
docker_version='5:29.10.0-1~ubuntu.24.04~noble'
apt-cache madison docker-ce | awk '{print $3}' | grep -Fx "$docker_version"
sudo apt-get install -y --no-remove "docker-ce=$docker_version" "docker-ce-cli=$docker_version" containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
curl -fsSL --retry 2 -H 'Accept: application/vnd.github+json' \
  https://api.github.com/repos/k3d-io/k3d/releases/tags/v5.9.0 -o release.json
k3d_digest=$(jq -r '.assets[] | select(.name == "k3d-linux-amd64") | .digest // empty' release.json)
if [[ ! "$k3d_digest" =~ ^sha256:[0-9a-f]{64}$ ]]; then
  curl -fsSL --retry 2 \
    https://github.com/k3d-io/k3d/releases/download/v5.9.0/checksums.txt -o checksums.txt
  k3d_digest=$(awk '{ sub(/\r$/, "", $NF); if ($NF == "k3d-linux-amd64") print "sha256:" $1 }' checksums.txt | head -n1)
fi
[[ "$k3d_digest" =~ ^sha256:[0-9a-f]{64}$ ]]
curl -fsSL --retry 2 https://github.com/k3d-io/k3d/releases/download/v5.9.0/k3d-linux-amd64 -o k3d-linux-amd64
printf '%s  k3d-linux-amd64\n' "${k3d_digest#sha256:}" | sha256sum -c -
curl -fsSL --retry 2 https://dl.k8s.io/release/v1.36.6/bin/linux/amd64/kubectl -o kubectl
curl -fsSL --retry 2 https://dl.k8s.io/release/v1.36.6/bin/linux/amd64/kubectl.sha256 -o kubectl.sha256
printf '%s  kubectl\n' "$(cat kubectl.sha256)" | sha256sum -c -
sudo install -m 0755 k3d-linux-amd64 /usr/local/bin/k3d
sudo install -m 0755 kubectl /usr/local/bin/kubectl
# Docker group is root-equivalent; only the already sudo-authorized lab account.
sudo usermod -aG docker "$(id -un)"
sudo docker version --format 'Docker server={{.Server.Version}}'
test "$(sudo docker version --format '{{.Server.Version}}')" = 29.10.0
k3d version
kubectl version --client
git --version
sudo docker run --rm hello-world
sudo docker ps -a --format '{{.Names}} {{.Status}}'
sudo k3d cluster list
dpkg-query -W docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
free -h
df -h /
echo DAAS_BASE_TOOLS_PASS
