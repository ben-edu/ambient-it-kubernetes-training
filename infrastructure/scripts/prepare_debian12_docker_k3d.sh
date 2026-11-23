#!/usr/bin/env bash
# Ambient IT — VM teaching baseline. PREP ONLY, never an in-class student exercise.
# Usage: bash prepare_debian12_docker_k3d.sh docker
#        bash prepare_debian12_docker_k3d.sh cli
# These phases intentionally do NOT create a Kubernetes cluster.
set -euo pipefail

if [[ "${1:-}" != "docker" && "${1:-}" != "cli" ]]; then
  printf 'Usage: bash %s {docker|cli}\n' "$0" >&2
  exit 2
fi
if [[ "$(id -u)" -eq 0 ]]; then
  echo 'Run as your NORMAL login user; the script calls sudo when needed.' >&2
  exit 2
fi
# shellcheck source=/etc/os-release
source /etc/os-release
if [[ "${ID:-}" != "debian" || "${VERSION_ID:-}" != "12" || "$(dpkg --print-architecture)" != "amd64" ]]; then
  echo 'STOP: This script targets Debian 12 amd64 on isolated lab VM ENV-01 only.' >&2
  exit 2
fi
printf '[PREP] date=%s phase=%s os=%s arch=%s\n' "$(date -Is)" "$1" "$PRETTY_NAME" "$(dpkg --print-architecture)"

if [[ "$1" == "docker" ]]; then
  for package in docker.io docker-compose docker-doc docker-buildx podman-docker containerd runc; do
    installed="$(dpkg-query -W -f='${Status}' "$package" 2>/dev/null || true)"
    if [[ "$installed" == "install ok installed" ]]; then
      printf 'STOP: conflicting package installed: %s\n' "$package" >&2
      exit 1
    fi
  done

  # Official Docker APT repository, following https://docs.docker.com/engine/install/debian/
  sudo apt-get update
  sudo apt-get install -y ca-certificates curl
  sudo install -m 0755 -d /etc/apt/keyrings
  sudo curl --fail --silent --show-error --location \
    https://download.docker.com/linux/debian/gpg \
    --output /etc/apt/keyrings/docker.asc
  sudo chmod a+r /etc/apt/keyrings/docker.asc

  # deb822 repo; no exposed admin ports. The command writes Docker's APT source only.
  printf 'Types: deb\nURIs: https://download.docker.com/linux/debian\nSuites: %s\nComponents: stable\nArchitectures: amd64\nSigned-By: /etc/apt/keyrings/docker.asc\n' \
    "$VERSION_CODENAME" | sudo tee /etc/apt/sources.list.d/docker.sources >/dev/null

  sudo apt-get update
  sudo apt-get install -y \
    docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
  sudo systemctl enable --now docker

  echo '[VERIFY] docker engine:'
  sudo docker version --format 'Server={{.Server.Version}} Client={{.Client.Version}}'
  echo '[VERIFY] hello-world:'
  sudo docker run --rm hello-world
  echo '[PREP] Docker installed/tested. Next: run script with cli phase.'
  exit 0
fi

# CLI phase: k3d and kubectl, once Docker's daemon and registry access work.
sudo docker info --format 'Docker server={{.ServerVersion}}' >/dev/null
workdir="$(mktemp -d)"
trap 'rm -rf "$workdir"' EXIT

# Official k3d installer itself and downloaded release both pinned to v5.9.0.
# Source: https://k3d.io/stable/
curl --fail --silent --show-error --location \
  https://raw.githubusercontent.com/k3d-io/k3d/v5.9.0/install.sh \
  --output "$workdir/install-k3d.sh"
TAG=v5.9.0 bash "$workdir/install-k3d.sh"
k3d version

# Official Kubernetes kubectl with version-aligned client from stable 1.36 channel,
# plus checksum validation from the same official release.
KUBECTL_VERSION="$(curl --fail --silent --show-error --location \
  https://dl.k8s.io/release/stable-1.36.txt)"
case "$KUBECTL_VERSION" in
  v1.36.*) ;;
  *) echo "STOP: unexpected kubectl version: $KUBECTL_VERSION" >&2; exit 1 ;;
esac
curl --fail --silent --show-error --location \
  "https://dl.k8s.io/release/${KUBECTL_VERSION}/bin/linux/amd64/kubectl" \
  --output "$workdir/kubectl"
curl --fail --silent --show-error --location \
  "https://dl.k8s.io/release/${KUBECTL_VERSION}/bin/linux/amd64/kubectl.sha256" \
  --output "$workdir/kubectl.sha256"
printf '%s  %s\n' "$(cat "$workdir/kubectl.sha256")" "$workdir/kubectl" | sha256sum --check

# The previous K3s uninstall may leave a dangling kubectl -> k3s symlink.
if [[ -L /usr/local/bin/kubectl ]]; then
  sudo rm -f /usr/local/bin/kubectl
fi
sudo install -o root -g root -m 0755 "$workdir/kubectl" /usr/local/bin/kubectl
kubectl version --client

# k3d uses Docker socket: group membership is root-equivalent. Test-only VM.
if ! id -nG "$(id -un)" | tr ' ' '\n' | grep -Fxq docker; then
  sudo usermod -aG docker "$(id -un)"
  echo '[ACTION] Log out/in or run: newgrp docker'
fi
echo '[NEXT] In a shell with Docker group active, verify: docker ps; k3d version; kubectl version --client'
echo '[NEXT] NO CLUSTER CREATED. The students will create it in classroom LAB J1-09.'
