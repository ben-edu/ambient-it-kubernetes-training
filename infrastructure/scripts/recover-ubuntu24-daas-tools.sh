#!/usr/bin/env bash
# Recovery after ENV03-01 stopped at k3d checksum parsing.
# Run on the SAME Ubuntu 24.04 DaaS master, as ambient-user, never on ENV-01.
set -euo pipefail
. /etc/os-release
test "$ID" = ubuntu
test "$VERSION_ID" = 24.04
test "$(dpkg --print-architecture)" = amd64
test "$(systemd-detect-virt)" = kvm
test "$(id -u)" -ne 0
command -v curl >/dev/null
command -v jq >/dev/null
command -v sha256sum >/dev/null
command -v git >/dev/null
test "$(sudo systemctl is-active docker)" = active
docker_server=$(sudo docker version --format '{{.Server.Version}}')
echo "DOCKER_SERVER=$docker_server"
test "$docker_server" = 29.10.0
for p in docker-ce docker-ce-cli containerd.io; do
  dpkg-query -W -f='${db:Status-Status}' "$p" 2>/dev/null | grep -qx installed
done
for c in k3d kubectl; do
  if command -v "$c" >/dev/null 2>&1; then
    echo "STOP: $c already exists; inspect before proceeding"
    exit 1
  fi
done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
echo '=== K3D RELEASE DIGEST FROM GITHUB API ==='
k3d_digest=''
if curl -fsSL --retry 2 -H 'Accept: application/vnd.github+json' \
  https://api.github.com/repos/k3d-io/k3d/releases/tags/v5.9.0 -o release.json; then
  k3d_digest=$(jq -r '.assets[] | select(.name == "k3d-linux-amd64") | .digest // empty' release.json)
fi
if [[ ! "$k3d_digest" =~ ^sha256:[0-9a-f]{64}$ ]]; then
  echo 'GitHub asset digest unavailable; trying release checksums with CRLF-safe parsing'
  curl -fsSL --retry 2 \
    https://github.com/k3d-io/k3d/releases/download/v5.9.0/checksums.txt -o checksums.txt
  k3d_digest=$(awk '{ sub(/\r$/, "", $NF); sub(/^\*/, "", $NF); if ($NF == "k3d-linux-amd64") print "sha256:" $1 }' checksums.txt | head -n1)
fi
if [[ ! "$k3d_digest" =~ ^sha256:[0-9a-f]{64}$ ]]; then
  echo 'STOP: no valid SHA-256 digest for k3d-linux-amd64'
  if [[ -f checksums.txt ]]; then sed -n '1,30l' checksums.txt; fi
  exit 1
fi
curl -fsSL --retry 2 \
  https://github.com/k3d-io/k3d/releases/download/v5.9.0/k3d-linux-amd64 -o k3d-linux-amd64
printf '%s  k3d-linux-amd64\n' "${k3d_digest#sha256:}" | sha256sum -c -
echo '=== KUBECTL ==='
curl -fsSL --retry 2 \
  https://dl.k8s.io/release/v1.36.6/bin/linux/amd64/kubectl -o kubectl
curl -fsSL --retry 2 \
  https://dl.k8s.io/release/v1.36.6/bin/linux/amd64/kubectl.sha256 -o kubectl.sha256
printf '%s  kubectl\n' "$(tr -d '\r\n' < kubectl.sha256)" | sha256sum -c -
sudo install -m 0755 k3d-linux-amd64 /usr/local/bin/k3d
sudo install -m 0755 kubectl /usr/local/bin/kubectl
sudo usermod -aG docker "$(id -un)"
echo '=== FINAL VALIDATION ==='
sudo docker version --format 'Docker server={{.Server.Version}}'
k3d version
kubectl version --client
git --version
sudo docker run --rm hello-world
sudo docker ps -a --format '{{.Names}} {{.Status}}'
sudo k3d cluster list
dpkg-query -W docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
id -nG
free -h
df -h /
echo DAAS_BASE_TOOLS_PASS
