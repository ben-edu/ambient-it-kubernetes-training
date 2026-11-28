#!/usr/bin/env bash
# DaaS Ubuntu only. Read-only except explicitly approved fallback tag.
set -euo pipefail
export LC_ALL=C
stop() { echo "STOP: $*" >&2; exit 1; }
root="$HOME/cloudshop-lab"
. /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 && "$(dpkg --print-architecture)" == amd64 && "$(systemd-detect-virt)" == kvm && "$(nproc)" -ge 6 && "$(id -u)" != 0 ]] || stop 'VM dédiée attendue'
[[ -z "${DOCKER_HOST:-}" && -z "${DOCKER_CONTEXT:-}" ]] || stop 'Docker distant interdit'
[[ "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" == unix:///var/run/docker.sock ]] || stop 'Docker local attendu'
[[ "$(docker version --format '{{.Server.Version}}')" == 29.10.0 ]] || stop 'Version Docker inattendue'
clusters=$(k3d cluster list --no-headers)
[[ -z "$clusters" ]] || stop 'Cluster déjà présent'
python3 - "$root/cache/versions.lock.json" <<'PY'
import json,subprocess,sys
from pathlib import Path
lock=json.loads(Path(sys.argv[1]).read_text())
refs=('cloudshop-monolith:1.0','cloudshop-catalogue:1.0','cloudshop-commandes:1.0','cloudshop-commandes:1.1','registry:3','python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df')
for ref in refs:
    entries=[x for x in lock if x['ref']==ref]
    if len(entries)!=1: raise SystemExit('STOP: lock entry absent/ambiguous: '+ref)
    obj=json.loads(subprocess.check_output(['docker','image','inspect',ref],timeout=15))[0]
    if obj['Id']!=entries[0]['id'] or obj['Architecture']!='amd64': raise SystemExit('STOP: golden mismatch: '+ref)
print('AM_GOLDEN_REFERENCES_OK=6')
PY
absent_tag() {
  local tags
  tags=$(docker image ls --format '{{.Repository}}:{{.Tag}}')
  if grep -Fxq "$1" <<< "$tags"; then stop "Tag déjà présent: $1"; fi
}
class_v1() { absent_tag cloudshop-catalogue:class-1.0; absent_tag cloudshop-commandes:class-1.0; }
case "${1:-}" in
  lock|retained) ;;
  start)
    class_v1; absent_tag cloudshop-commandes:class-1.1
    names=$(docker ps -a --format '{{.Names}}')
    [[ -z "$names" || "$names" == cloudshop-registry ]] || stop 'Conteneur inattendu avant cours'
    networks=$(docker network ls --format '{{.Name}}')
    if grep -Fxq cloudshop-lab <<< "$networks"; then stop 'Réseau TP déjà présent'; fi
    for p in 18080 18081; do listeners=$(ss -lntH "sport = :$p"); [[ -z "$listeners" ]] || stop "Port $p occupé"; done
    ;;
  build-v1) class_v1; absent_tag cloudshop-commandes:class-1.1 ;;
  build-v11) absent_tag cloudshop-commandes:class-1.1 ;;
  fallback-catalogue|fallback-commandes-v1|fallback-commandes-v11)
    case "$1" in
      fallback-catalogue) src=cloudshop-catalogue:1.0; dst=cloudshop-catalogue:class-1.0;;
      fallback-commandes-v1) src=cloudshop-commandes:1.0; dst=cloudshop-commandes:class-1.0;;
      fallback-commandes-v11) src=cloudshop-commandes:1.1; dst=cloudshop-commandes:class-1.1;;
    esac
    absent_tag "$dst"
    read -r -p "Saisir FALLBACK NON BUILD après accord formateur : " answer
    [[ "$answer" == 'FALLBACK NON BUILD' ]] || stop 'Annulé'
    absent_tag "$dst"
    docker tag "$src" "$dst"
    srcid=$(docker image inspect --format '{{.Id}}' "$src")
    dstid=$(docker image inspect --format '{{.Id}}' "$dst")
    [[ -n "$srcid" && "$srcid" == "$dstid" ]] || stop 'ID fallback différent'
    echo "NON_BUILD_FALLBACK $dst"
    ;;
  *) stop 'Mode invalide';;
esac
printf 'AM_GUARD_OK %s\n' "$1"
