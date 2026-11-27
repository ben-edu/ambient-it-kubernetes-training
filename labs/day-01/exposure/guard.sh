#!/usr/bin/env bash
# Source only in the dedicated DaaS lab. Read-only destination checks.
set -euo pipefail
stop() { echo "STOP: $*" >&2; exit 1; }
. /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 && "$(nproc)" -ge 6 && "$(id -u)" -ne 0 ]] || stop "VM de formation attendue"
[[ "$(systemd-detect-virt)" == kvm ]] || stop "VM KVM attendue"
[[ -z "${DOCKER_HOST:-}" && -z "${DOCKER_CONTEXT:-}" ]] || stop "Docker distant ou contexte forcé"
[[ "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" == unix:///var/run/docker.sock ]] || stop "Docker local attendu"
[[ "${KUBECONFIG:-}" == "$HOME/.cloudshop-kubeconfig" ]] || stop "Kubeconfig dédié attendu"
[[ "$(kubectl config current-context)" == k3d-cloudshop-k8s ]] || stop "Contexte inattendu"
[[ "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" == https://127.0.0.1:16443 ]] || stop "API inattendue"
[[ "$(k3d cluster list --no-headers | awk '{print $1}')" == cloudshop-k8s ]] || stop "Cluster inattendu"
[[ "$(kubectl get nodes -o name | sort)" == "$(printf '%s\n' node/k3d-cloudshop-k8s-agent-0 node/k3d-cloudshop-k8s-agent-1 node/k3d-cloudshop-k8s-server-0)" ]] || stop "Nœuds inattendus"
