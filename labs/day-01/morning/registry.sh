#!/usr/bin/env bash
# PREP after snapshot + VM individualization; no credentials in Git/arguments.
set -euo pipefail
umask 077
export LC_ALL=C
cd "$(dirname "$0")"
bash am.sh lock
stop() { echo "STOP: $*" >&2; exit 1; }
dir="$HOME/.cloudshop-registry"
trust=/etc/docker/certs.d/127.0.0.1:15000
name=cloudshop-registry
volume=cloudshop-registry-data
url=https://127.0.0.1:15000
exists() { [[ -e "$1" || -L "$1" ]]; }
for c in openssl htpasswd curl python3 sudo ss; do command -v "$c" >/dev/null || stop "Dépendance PREP absente: $c"; done
fresh() {
  local containers volumes listeners tags
  containers=$(docker ps -aq); volumes=$(docker volume ls -q)
  [[ -z "$containers" && -z "$volumes" ]] || stop 'État golden sans conteneurs/volumes attendu'
  listeners=$(ss -lntH 'sport = :15000')
  [[ -z "$listeners" ]] || stop 'Port occupé'
  ! exists "$dir" && ! exists "$trust" || stop 'Dossier déjà présent'
  [[ ! -L /etc/docker && ! -L /etc/docker/certs.d ]] || stop 'Chemin CA symlink'
  tags=$(docker image ls --format '{{.Repository}}:{{.Tag}}')
  if grep -q '^127\.0\.0\.1:15000/' <<< "$tags"; then stop 'Tags locaux registre déjà présents'; fi
}
identity() {
  [[ -d "$dir" && ! -L "$dir" && -f "$dir/container.id" && ! -L "$dir/container.id" ]] || stop 'Identité PREP absente'
  [[ "$(stat -c '%u:%a' "$dir")" == "$(id -u):700" ]] || stop 'Dossier privé attendu'
  [[ "$(docker inspect --type container --format '{{.Id}}' "$name")" == "$(cat "$dir/container.id")" ]] || stop 'Identité conteneur différente'
  [[ "$(docker inspect --type container --format '{{.State.Running}} {{.Image}} {{index .Config.Labels "training.cloudshop.role"}}' "$name")" == "true $(docker image inspect --format '{{.Id}}' registry:3) registry" ]] || stop 'Registre non conforme'
  [[ "$(docker inspect --type container --format '{{json .HostConfig.PortBindings}}' "$name")" == '{"5000/tcp":[{"HostIp":"127.0.0.1","HostPort":"15000"}]}' ]] || stop 'Publication différente'
  cmp -s "$dir/ca.crt" "$trust/ca.crt" || stop 'CA Docker différente'
  openssl verify -CAfile "$dir/ca.crt" -verify_ip 127.0.0.1 "$dir/tls/registry.crt" >/dev/null
  openssl x509 -in "$dir/tls/registry.crt" -checkend 86400 -noout >/dev/null || stop 'Certificat expire bientôt'
}
request() {
  # auth via terminal prompt only; body private, never printed.
  local path="$1"; shift
  curl --noproxy '*' --proto '=https' --cacert "$dir/ca.crt" --max-time 15 -sS -o "$body" -w '%{http_code}' "$@" "$url$path"
}
case "${1:-}" in
  preflight) fresh; echo REGISTRY_PREFLIGHT_OK;;
  create)
    fresh
    read -r -p 'Saisir CREER REGISTRE après accord et snapshot : ' answer
    [[ "$answer" == 'CREER REGISTRE' ]] || stop 'Annulé'
    sudo -v
    fresh
    mkdir -m 700 "$dir"
    mkdir -m 700 "$dir/tls" "$dir/auth"
    openssl req -x509 -newkey rsa:3072 -nodes -sha256 -days 90 -keyout "$dir/ca.key" -out "$dir/ca.crt" -subj '/CN=CloudShop Lab CA' -addext 'basicConstraints=critical,CA:TRUE' -addext 'keyUsage=critical,keyCertSign,cRLSign'
    openssl req -new -newkey rsa:2048 -nodes -keyout "$dir/tls/registry.key" -out "$dir/registry.csr" -subj '/CN=127.0.0.1'
    printf '%s\n' 'basicConstraints=critical,CA:FALSE' 'keyUsage=critical,digitalSignature,keyEncipherment' 'extendedKeyUsage=serverAuth' 'subjectAltName=IP:127.0.0.1' > "$dir/server.ext"
    openssl x509 -req -in "$dir/registry.csr" -CA "$dir/ca.crt" -CAkey "$dir/ca.key" -CAcreateserial -out "$dir/tls/registry.crt" -days 30 -sha256 -extfile "$dir/server.ext"
    htpasswd -Bc "$dir/auth/htpasswd" cloudshop
    openssl verify -CAfile "$dir/ca.crt" -verify_ip 127.0.0.1 "$dir/tls/registry.crt"
    ! exists "$trust" || stop 'Collision CA'
    sudo install -d -m 0755 "$trust"
    sudo install -m 0644 "$dir/ca.crt" "$trust/ca.crt"
    docker volume create --label training.cloudshop=true --label training.cloudshop.role=registry "$volume" >/dev/null
    image=$(docker image inspect --format '{{.Id}}' registry:3)
    docker run -d --pull=never --name "$name" --label training.cloudshop=true --label training.cloudshop.role=registry \
      -p 127.0.0.1:15000:5000 \
      --mount "type=volume,source=$volume,target=/var/lib/registry" \
      --mount "type=bind,source=$dir/tls,target=/certs,readonly" \
      --mount "type=bind,source=$dir/auth,target=/auth,readonly" \
      -e REGISTRY_HTTP_TLS_CERTIFICATE=/certs/registry.crt -e REGISTRY_HTTP_TLS_KEY=/certs/registry.key \
      -e REGISTRY_AUTH=htpasswd -e 'REGISTRY_AUTH_HTPASSWD_REALM=CloudShop Lab' -e REGISTRY_AUTH_HTPASSWD_PATH=/auth/htpasswd "$image" > "$dir/container.id"
    echo 'REGISTRY_CREATED — verify séparément, ne pas relancer create';;
  verify|target-monolith|target-commandes)
    identity
    body=$(mktemp "$dir/.response.XXXXXX")
    trap 'rm -f -- "$body"' EXIT
    if [[ "$1" == verify ]]; then
      [[ "$(request /v2/)" == 401 ]] || stop '401 attendu sans auth'
      [[ "$(request /v2/ --user cloudshop)" == 200 ]] || stop '200 attendu avec auth'
      [[ "$(request '/v2/_catalog?n=1' --user cloudshop)" == 200 ]] || stop 'Catalogue inaccessible'
      python3 - "$body" <<'PY'
import json,sys
from pathlib import Path
if json.loads(Path(sys.argv[1]).read_text()).get('repositories') != []: raise SystemExit('STOP: registre non vide')
PY
      echo REGISTRY_EMPTY_TLS_AUTH_OK
    else
      case "$1" in
        target-monolith) repo=lab01/cloudshop-monolith; tag=1.0;;
        target-commandes) repo=lab01/cloudshop-commandes; tag=class-1.1;;
      esac
      tags=$(docker image ls --format '{{.Repository}}:{{.Tag}}')
      if grep -Fxq "127.0.0.1:15000/$repo:$tag" <<< "$tags"; then stop 'Tag local déjà présent'; fi
      [[ "$(request "/v2/$repo/manifests/$tag" --user cloudshop -H 'Accept: application/vnd.oci.image.manifest.v1+json, application/vnd.oci.image.index.v1+json, application/vnd.docker.distribution.manifest.v2+json, application/vnd.docker.distribution.manifest.list.v2+json')" == 404 ]] || stop 'Cible distante non libre ou erreur'
      python3 - "$body" <<'PY'
import json,sys
from pathlib import Path
errors=json.loads(Path(sys.argv[1]).read_text()).get('errors',[])
if not errors or any(e.get('code') not in ('NAME_UNKNOWN','MANIFEST_UNKNOWN') for e in errors): raise SystemExit('STOP: absence distante non prouvée')
PY
      echo "REGISTRY_TARGET_FREE $repo:$tag"
    fi;;
  *) stop 'Mode invalide';;
esac
