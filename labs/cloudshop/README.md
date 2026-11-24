# CloudShop — prototype J1-AM

[DECISION 24/11/2026] Spécification v0.1 approuvée par le formateur. [Référence](../../docs/architecture/CLOUDSHOP_J1_AM_SPEC.md).
[PROPOSAL] Prototype PREPARED, premier build et run monolithe observés, API nominale validée ; UI/registre et autres tests à faire. Python 3.12 slim Bookworm + bibliothèque standard, pas de pip. Trois Dockerfiles distincts, le Catalogue ne contient pas le calcul de Commandes en variante distribuée. Les étudiants n'écrivent pas le code Python. Base publique python:3.12-slim-bookworm ; [OBSERVED 24/11] pull ENV-01 réussi, amd64. [DECISION] Base verrouillée pour le prototype : `python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df`. Utiliser ce digest complet pour tous les builds ; relever architecture et IDs des images. Les versions applicatives locales ne sont pas publiées ni déclarées immuables avant validation. L'image Commandes 1.1 change le message via un argument de build inscrit dans un fichier, non via configuration d'exécution.

## Protocole ENV-01 — une micro-action à la fois
Voir [journal](../../tests/CLOUDSHOP_ENV01.md). Ne pas exécuter l'ensemble en bloc. Après chaque étape, transmettre les sorties au formateur, vérifier et arrêter en cas d'écart. Aucune production, aucun cluster ; sudo réservé au diagnostic ciblé des ports si nécessaire. Sauvegarde lab déclarée précédemment ; vérifier environnement avant modification.

### PREP-00 : lecture seule
```bash
date -Is
hostname
cat /etc/os-release | grep -E '^(PRETTY_NAME|VERSION_ID)='
nproc
free -h
df -h /
docker version --format 'Docker client={{.Client.Version}} serveur={{.Server.Version}}'
docker ps -a --format '{{.Names}} {{.Status}} {{.Ports}}'
docker image ls --format '{{.Repository}}:{{.Tag}} {{.Size}}'
docker network ls --format '{{.Name}} {{.Driver}}'
ss -lntH '( sport = :18080 or sport = :18081 )'
command -v git curl
```
Attendu : machine lab confirmée, Docker accessible, ports libres, aucune collision CloudShop. Pas d'écriture, rollback inutile. Ne pas partager de secrets ; expurger hostname si nécessaire. Accès Git privé à vérifier séparément ; authentification existante ou transfert d'archive approuvé, jamais de token dans le chat.

### PREP-01 : source et base
[PREP-01a] Vérifier accès HTTPS existant en lecture seule, sans saisie de secret :
```bash
GIT_TERMINAL_PROMPT=0 git ls-remote --exit-code https://github.com/ben-edu/ambient-it-kubernetes-training.git refs/heads/main
```
Attendu : SHA et refs/heads/main. En cas d'échec, arrêter et choisir un accès autorisé ou transfert d'archive. Ne pas copier de secret dans le chat.

[PREP-01b] PREP-01b : créer une clé SSH ED25519 dédiée sur ENV-01 sans écraser une clé existante, puis ajouter uniquement la clé publique comme Deploy Key en lecture seule dans les paramètres de ce dépôt. Vérifier l'empreinte du serveur GitHub via https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints avant toute acceptation. Tester ensuite `GIT_SSH_COMMAND="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes" git ls-remote --exit-code git@github.com:ben-edu/ambient-it-kubernetes-training.git refs/heads/main`. Aucun secret dans Git/chat ; révocation de la Deploy Key à la fin du lab. Pas de modification des clés personnelles ni de la visibilité du dépôt.
Créer la clé sans écrasement :
```bash
mkdir -p ~/.ssh
if [ ! -e ~/.ssh/cloudshop_env01 ] && [ ! -e ~/.ssh/cloudshop_env01.pub ]; then
  ssh-keygen -t ed25519 -f ~/.ssh/cloudshop_env01 -C 'cloudshop-env01-readonly'
else
  echo 'Clé existante : ne pas écraser'
fi
cat ~/.ssh/cloudshop_env01.pub
```
Passphrase recommandée ; ne jamais afficher la clé privée. Dans Settings > Deploy keys > Add deploy key : titre CloudShop ENV-01, coller la clé publique, laisser Allow write access décoché. Attendre le résultat ls-remote avant clone. Révoquer la clé du dépôt après usage. Référence : https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys.

[PREP-01c] Après accès SSH validé, clone dans un répertoire neuf. Ne rien écraser si le chemin existe :
```bash
if [ -e "$HOME/ambient-it-kubernetes-training" ]; then
  echo 'Destination exists; stop'
else
  git -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" clone --branch main --single-branch git@github.com:ben-edu/ambient-it-kubernetes-training.git "$HOME/ambient-it-kubernetes-training"
fi
```
Après clone réussi uniquement :
```bash
cd "$HOME/ambient-it-kubernetes-training" && git rev-parse HEAD && git status --short && ls -la labs/cloudshop
```
Le clone écrit seulement dans le nouveau répertoire ; le réglage SSH s'applique à cette commande, pas à la configuration globale. Vérifier la révision et les fichiers avant la suite.

[PREP-01d] Depuis labs/cloudshop, pull public et mesure :
```bash
time docker pull python:3.12-slim-bookworm
docker image inspect python:3.12-slim-bookworm --format 'Digest={{index .RepoDigests 0}} Architecture={{.Architecture}} ID={{.Id}} Size={{.Size}}'
docker image ls
df -h /
```
[OBSERVED] PREP-01d validé, voir journal ; digest ci-dessous.

[PREP-01e] Build après validation de la base :
```bash
BASE_IMAGE='python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df'
if docker image inspect cloudshop-monolith:1.0 >/dev/null 2>&1; then
  echo 'Tag already exists; stop'
else
  time docker build --build-arg BASE_IMAGE="$BASE_IMAGE" -f Dockerfile.monolith -t cloudshop-monolith:1.0 . && \
  docker image inspect cloudshop-monolith:1.0 --format 'ID={{.Id}} Architecture={{.Architecture}} Size={{.Size}} User={{.Config.User}}'
fi
```
Écriture : cache/images Docker uniquement. Ne pas écraser un tag existant sans vérification. Digest de base verrouillé ci-dessus et dans le journal ; conserver les IDs et mesures des images construites. Pull du monolithe en classe : registre lab autorisé à préparer ; une archive docker save/load contrôlée est un fallback distinct de pull. Le registre privé authentifié et son test refus/autorisation restent OPEN (pas de publication sur compte réel). Le pull public de la base est testé séparément.

[PREP-01f] Après premier build réussi avec avertissement InvalidDefaultArgInFrom, les trois Dockerfiles ont été corrigés avec BASE_IMAGE par défaut = digest fixé. Synchroniser la source sans écraser les modifications locales :
```bash
cd ~/ambient-it-kubernetes-training
 git status --short
# Si arbre propre uniquement :
git -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" pull --ff-only
git rev-parse HEAD
git status --short
head -n 1 labs/cloudshop/Dockerfile.{monolith,catalogue,commandes}
```
[OBSERVED] PREP-01f validé, checkout 1d50e727042d163f565ae48fb4b638d0ddfdc0ab, voir journal.

[PREP-01g] Rebuild de contrôle (aucune publication) :
```bash
cd ~/ambient-it-kubernetes-training/labs/cloudshop
docker tag cloudshop-monolith:1.0 cloudshop-monolith:pre-fix
time docker build -f Dockerfile.monolith -t cloudshop-monolith:1.0 .
docker image inspect cloudshop-monolith:1.0 --format 'ID={{.Id}} Architecture={{.Architecture}} Size={{.Size}} User={{.Config.User}}'
docker image ls --filter reference='cloudshop-monolith:*'
```
Vérifier que le tag de sauvegarde est neuf ou pointe déjà vers l'image initiale ; arrêter si tag inattendu ou si la sauvegarde échoue. Retour arrière par retag de pre-fix après contrôle si nécessaire. Attendu : succès sans avertissement InvalidDefaultArgInFrom, utilisateur non-root. [OBSERVED] Nouvelle image et sauvegarde confirmées ; sortie build/temps absents, absence avertissement à revalider au replay. Autoriser run de test.

### CLASS/TP — répétition formateur (CS-01/02)
[CS-01a] Premier run local, précontrôle nom/port puis health/produits/commande :
```bash
docker ps -a --filter name=cloudshop-monolith
ss -lntH 'sport = :18080'
# Seulement si aucun conteneur homonyme et port libre :
time docker run -d --name cloudshop-monolith --label training.cloudshop=true -p 127.0.0.1:18080:8080 cloudshop-monolith:1.0
sleep 2
docker ps -a --filter name=cloudshop-monolith
docker logs --tail 10 cloudshop-monolith
curl --fail --max-time 5 -sS -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/health
curl --fail --max-time 5 -sS -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/api/products
curl --fail --max-time 5 -sS -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18080/api/orders
```
[OBSERVED] CS-01a validé API nominale, voir journal.

[CS-01b] Sur ENV-01 (lecture seule hors requêtes HTTP) :
```bash
docker ps --filter name=cloudshop-monolith
docker logs --tail 10 cloudshop-monolith
docker stats --no-stream --format '{{.Name}} {{.CPUPerc}} {{.MemUsage}}' cloudshop-monolith
curl --fail --max-time 5 -sS -o /dev/null -w 'HTTP %{http_code}\n' http://127.0.0.1:18080/
```
Depuis le poste client, utiliser la connexion SSH autorisée habituelle :
```bash
ssh -p 2282 -N -o ExitOnForwardFailure=yes -L 127.0.0.1:28080:127.0.0.1:18080 ben@<hote-SSH-ENV01>
```
Exécuter sur le poste qui héberge le navigateur (PowerShell sur Windows), pas dans la session SSH de la VM. Port 2282 indiqué pour ENV-01 ; adapter au port réel des autres VM. Remplacer le nom d'hôte et garder les options/chemin SSH habituels si nécessaire. Première tentative depuis ENV-01 sur port 22 refusée ; [OBSERVED 24/11] tunnel Windows sur 2282 confirmé par Test-NetConnection et curl.exe /health HTTP 200. Le terminal sans invite après authentification est normal avec -N. [OBSERVED] Capture navigateur avec /?utm_source=chatgpt.com renvoie Route inconnue (comparaison du chemin complet dans ancienne image). Correctif central route_path rédigé, non exécuté. Saisir URL nue manuellement pour finir la preuve initiale. Avant validation définitive, synchroniser le correctif, construire un tag candidat distinct, remplacer le conteneur avec rollback préservé, vérifier / et /?utm_source=chatgpt.com (HTML 200), /health?probe=1 et /api/products?probe=1 (200), POST /api/orders?probe=1 (P01 x2 = 5000, 200), /inconnue?probe=1 (404). Régression en microservices à CS-03. Ne pas modifier VPN ni pare-feu. [OBSERVED 24/11] Rendu et commande navigateur sur URL nue confirmés par capture, 50 EUR, même instance Catalogue/Commandes ; stats 15.66 MiB et 0.01 % CPU, voir journal. Garder le tunnel ouvert, navigateur http://127.0.0.1:28080, Clavier quantité 2, Commander ; attendre preuve UI expurgée. Fermer le tunnel avec Ctrl+C après essai. Aucun port public. Stats instantanées, pas pic. Attendre résultats avant CS-02 ; distribution registre reste distincte. Retour arrière : arrêt ciblé du conteneur. Les commandes suivantes constituent la séquence complète de référence, ne pas répéter docker run sur un nom existant :
```bash
time docker run -d --name cloudshop-monolith --label training.cloudshop=true -p 127.0.0.1:18080:8080 cloudshop-monolith:1.0
curl --fail --max-time 5 http://127.0.0.1:18080/health
curl --fail --max-time 5 http://127.0.0.1:18080/api/products
curl --fail --max-time 5 -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18080/api/orders
docker ps --filter name=cloudshop-monolith
docker logs --tail 10 cloudshop-monolith
docker exec cloudshop-monolith cat /app/VERSION
docker inspect --format '{{.Id}} {{.Image}} {{.State.Status}}' cloudshop-monolith
docker stop cloudshop-monolith
curl --max-time 5 http://127.0.0.1:18080/health
docker start cloudshop-monolith
curl --fail --max-time 5 http://127.0.0.1:18080/health
```
Attendu : 3 produits, total_cents 5000, arrêt = échec de connexion (attendu), reprise 200 après démarrage. Réessayer manuellement après quelques secondes si démarrage en cours. Navigateur via tunnel SSH existant et autorisé, forwarding local 18080 vers 127.0.0.1:18080 de la VM ; aucune ouverture publique.

### CS-01c — préparation du correctif de routage
```bash
cd ~/ambient-it-kubernetes-training
git status --short
# Si arbre propre uniquement :
git -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" pull --ff-only
git rev-parse HEAD
git status --short
git merge-base --is-ancestor d8aa4d23e70854e4828c82b820b9b15ed24585ce HEAD && echo ROUTE_FIX_PRESENT
```
Après succès et ROUTE_FIX_PRESENT seulement :
```bash
cd ~/ambient-it-kubernetes-training/labs/cloudshop
if docker image inspect cloudshop-monolith:1.0-routefix >/dev/null 2>&1; then
  echo 'Candidate tag already exists; stop'
else
  time docker build --progress=plain -f Dockerfile.monolith -t cloudshop-monolith:1.0-routefix . && docker image inspect cloudshop-monolith:1.0-routefix --format 'ID={{.Id}} Architecture={{.Architecture}} Size={{.Size}} User={{.Config.User}}'
fi
```
Ne pas arrêter le conteneur actif ; attendre preuve de build avant test sur port loopback distinct et remplacement contrôlé. Correctif non validé. 

### CS-01d — régression HTTP du candidat (PREP hors classe)
[OBSERVED] Build candidat réussi (11.208 s), ID 7d02baff8247 ; voir journal. Sur ENV-01, vérifier le nom et le port :
```bash
docker ps -a --filter name=cloudshop-monolith-routefix
ss -lntH 'sport = :18082'
```
Si aucun conteneur homonyme et port libre :
```bash
time docker run -d --name cloudshop-monolith-routefix --label training.cloudshop=true -p 127.0.0.1:18082:8080 cloudshop-monolith:1.0-routefix
sleep 2
docker ps --filter name=cloudshop-monolith
```
Puis tester, sans `--fail` pour observer également le 404 attendu :
```bash
BASE_URL=http://127.0.0.1:18082
for route in '/' '/?utm_source=chatgpt.com' '/health?probe=1' '/api/products?probe=1' '/inconnue?probe=1'; do
  printf '%s ' "$route"
  curl -sS --max-time 5 -o /dev/null -w 'HTTP %{http_code} | %{content_type}\n' "$BASE_URL$route"
done
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' "$BASE_URL/api/orders?probe=1"
docker logs --tail 10 cloudshop-monolith-routefix
```
Attendu : 200 HTML pour les deux premières routes, 200 JSON pour health et products, 404 pour inconnue, commande HTTP 200 avec total_cents=5000 et instance du candidat. Conserver ancien monolithe actif ; aucune modification de VPN, tunnel, pare-feu ou tag existant. Retour arrière si nécessaire : `docker stop cloudshop-monolith-routefix` (arrêt du candidat uniquement, ne pas exécuter avant preuve). [OBSERVED 24/11] CS-01d EXECUTED_PASS 6/6, voir journal ; durée run non fournie.

### CS-01e — promotion locale contrôlée (PREP hors classe)
Vérifier les deux conteneurs et tags :
```bash
docker ps -a --filter name=cloudshop-monolith
docker image ls --filter reference='cloudshop-monolith:*'
```
Si état conforme aux observations (ancien 508fba4b6736, candidat 057b433f9b8f) et sauvegardes absentes, promotion avec interruption courte prévue :
```bash
(
  set -e
  test "$(docker inspect --format '{{.Id}}' cloudshop-monolith)" = '508fba4b67365552f85e256094867cd6053b7ca594da28e92639240cf3025859'
  test "$(docker image inspect --format '{{.Id}}' cloudshop-monolith:1.0-routefix)" = 'sha256:7d02baff8247b8712e083210a929cdf4d19acfdf4cf130caea61b48fefbb18a3'
  if docker container inspect cloudshop-monolith-before-routefix >/dev/null 2>&1 || docker image inspect cloudshop-monolith:1.0-before-routefix >/dev/null 2>&1; then
    echo 'Backup name already exists; stop'
    exit 1
  fi
  docker tag cloudshop-monolith:1.0 cloudshop-monolith:1.0-before-routefix
  docker stop cloudshop-monolith
  docker rename cloudshop-monolith cloudshop-monolith-before-routefix
  docker tag cloudshop-monolith:1.0-routefix cloudshop-monolith:1.0
  time docker run -d --name cloudshop-monolith --label training.cloudshop=true -p 127.0.0.1:18080:8080 cloudshop-monolith:1.0
)
```
Si succès, vérifier :
```bash
docker ps -a --filter name=cloudshop-monolith
docker inspect --format 'ID={{.Id}} Image={{.Image}} Status={{.State.Status}}' cloudshop-monolith
curl -sS --max-time 5 -o /dev/null -w 'HTTP %{http_code} | %{content_type}\n' 'http://127.0.0.1:18080/?utm_source=chatgpt.com'
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' 'http://127.0.0.1:18080/api/orders'
```
Attendu : nouvelle instance sur 18080, image 7d02baff8247, HTML 200 avec query, commande 5000 centimes 200. Refaire navigateur avec tunnel existant. Aucun push, aucun rm, candidat 18082 conservé jusqu'à confirmation. Si erreur, arrêter et transmettre sorties ; rollback après vérification état : arrêter/renommer nouveau conteneur si créé, restaurer nom ancien conteneur, retagger 1.0-before-routefix en 1.0, docker start ancien. Pas de rollback automatique ni suppression globale. CS-02 stop/start reste distinct. [OBSERVED] Promotion HTTP réussie, voir journal ; navigateur final à confirmer, ancien Exited 137 à diagnostiquer.

### CS-01f / CS-02 — navigateur final et cycle de vie
Confirmer dans le navigateur Windows, via tunnel existant, http://127.0.0.1:28080/?utm_source=chatgpt.com ; Clavier x2, confirmation 50 EUR, instance 560ffe69779f. Puis sur ENV-01 :
```bash
docker inspect --format 'ExitCode={{.State.ExitCode}} OOMKilled={{.State.OOMKilled}} FinishedAt={{.State.FinishedAt}}' cloudshop-monolith-before-routefix
docker ps --filter name=cloudshop-monolith
docker logs --tail 10 cloudshop-monolith
docker exec cloudshop-monolith cat /app/VERSION
docker exec cloudshop-monolith id
```
Si UI correcte et monolithe actif, stop/start contrôlé du seul conteneur principal (interruption volontaire), avec mesure :
```bash
time docker stop cloudshop-monolith
docker inspect --format 'Status={{.State.Status}} ExitCode={{.State.ExitCode}} OOMKilled={{.State.OOMKilled}}' cloudshop-monolith
curl -sS --max-time 5 -o /dev/null -w 'HTTP %{http_code}\n' http://127.0.0.1:18080/
time docker start cloudshop-monolith
sleep 2
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/health
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18080/api/orders
docker inspect --format 'ID={{.Id}} Image={{.Image}} Status={{.State.Status}}' cloudshop-monolith
```
Le curl après stop doit échouer avec HTTP 000 (pas un statut HTTP serveur) ; continuer au start. Si stop échoue, interrompre et transmettre erreur. Si start réussit mais app pas encore prête, vérifier logs et retester après quelques secondes. Attendu : 200 après reprise, total 5000 centimes, même ID avant/après. Comparer exit code et OOMKilled ; ne pas déduire OOM de 137 seul. Aucun autre conteneur arrêté ou supprimé. Rétablissement par docker start du principal si nécessaire. Attendre preuves avant CS-03.
 
### CS-03a — précontrôle et build des deux services 1.0
[OBSERVED] CS-01f/CS-02 déclarés conformes par le formateur, sorties absentes ; revalidation requise pour clôture et mesures. Ne pas bloquer CS-03. Sur ENV-01 :
```bash
cd ~/ambient-it-kubernetes-training/labs/cloudshop
git status --short
git merge-base --is-ancestor d8aa4d23e70854e4828c82b820b9b15ed24585ce HEAD && echo ROUTE_FIX_PRESENT
docker ps -a --filter name=cloudshop
docker network ls --filter name=cloudshop-lab
docker image ls --filter reference='cloudshop-catalogue:*' --filter reference='cloudshop-commandes:*'
ss -lntH 'sport = :18081'
```
Si arbre propre, ROUTE_FIX_PRESENT, aucun conteneur cible Catalogue/Commandes, réseau cloudshop-lab absent, port 18081 libre et tags 1.0 absents :
```bash
time docker build --progress=plain -f Dockerfile.catalogue -t cloudshop-catalogue:1.0 . &&
time docker build --progress=plain -f Dockerfile.commandes -t cloudshop-commandes:1.0 . &&
docker image inspect cloudshop-catalogue:1.0 cloudshop-commandes:1.0 --format 'Tags={{.RepoTags}} ID={{.Id}} Size={{.Size}} User={{.Config.User}} Architecture={{.Architecture}}'
```
Ne pas écraser de tag existant ; si collision transmettre état. Conserver monolithe et sauvegardes. Attendre sorties de build avant réseau et run. Version 1.1 réservée à CS-05. Le digest Python est déjà fixé par défaut dans les Dockerfiles ; pas de variable BASE_IMAGE requise pour ces commandes.

### CS-03b — réseau bridge et lancement des services
[OBSERVED] Les deux images 1.0 existent, voir journal. Précontrôle :
```bash
docker ps -a --filter name=cloudshop
docker network ls --filter name=cloudshop-lab
ss -lntH 'sport = :18081'
```
Seulement si noms cloudshop-commandes/cloudshop-catalogue absents, réseau cloudshop-lab absent, port 18081 libre :
```bash
docker network create --driver bridge --label training.cloudshop=true cloudshop-lab &&
time docker run -d --name cloudshop-commandes --network cloudshop-lab --network-alias commandes --label training.cloudshop=true cloudshop-commandes:1.0 &&
time docker run -d --name cloudshop-catalogue --network cloudshop-lab --label training.cloudshop=true -p 127.0.0.1:18081:8080 cloudshop-catalogue:1.0
```
Si erreur, ne pas répéter aveuglément les créations ; transmettre état. Si succès :
```bash
docker ps --filter name=cloudshop
docker network inspect cloudshop-lab --format 'Driver={{.Driver}} Containers={{range .Containers}}{{.Name}} {{end}}'
docker exec cloudshop-catalogue python -c 'import socket; print(socket.gethostbyname("commandes"))'
docker exec cloudshop-catalogue python -c 'from urllib.request import urlopen; print(urlopen("http://commandes:8080/health",timeout=5).read().decode())'
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/info
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18081/api/orders
docker logs --tail 5 cloudshop-catalogue
docker logs --tail 5 cloudshop-commandes
```
Attendu : deux conteneurs sur bridge, DNS commandes résolu, health interne OK, info Catalogue et POST HTTP 200, total_cents=5000, instance Commandes distincte de Catalogue ; logs des deux. Le bridge dédié n'est pas une interdiction de sortie Internet ; Commandes n'a pas de publication de port hôte. Aucun changement VPN/pare-feu. Garder monolithe pour comparaison. [OBSERVED 24/11] CS-03b réseau/DNS/HTTP/commande nominale validés, voir journal.

### CS-03c — équivalence A/B et accès navigateur
Sur ENV-01, comparer 18080 et 18081 :
```bash
for port in 18080 18081; do
  echo "=== PORT $port ==="
  curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' "http://127.0.0.1:$port/api/products?probe=1"
  for payload in '{"product_id":"P01","quantity":2}' '{"product_id":"P99","quantity":2}' '{"product_id":"P01","quantity":0}' '{"product_id":"P01","quantity":true}'; do
    echo "$payload"
    curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d "$payload" "http://127.0.0.1:$port/api/orders?probe=1"
  done
done
docker exec cloudshop-catalogue python -c 'from urllib.request import Request,urlopen; import json; r=Request("http://commandes:8080/internal/orders?probe=1",data=json.dumps({"product":{"id":"P01","name":"Clavier","price_cents":2500},"quantity":2}).encode(),headers={"Content-Type":"application/json"},method="POST"); s=urlopen(r,timeout=5); print(s.status,s.read().decode())'
docker stats --no-stream cloudshop-monolith cloudshop-catalogue cloudshop-commandes
```
Attendu pour chaque architecture : produits identiques, P01 x2 = 5000 centimes HTTP 200, P99 HTTP 404, quantités 0 et true HTTP 400 ; instances attendues différentes entre Catalogue et Commandes en B. POST interne avec query HTTP 200. Stats ponctuelles, pas capacité maximale.
Sur Windows, ouvrir un second PowerShell et garder le premier tunnel actif :
```powershell
ssh -p 2282 -N -o ExitOnForwardFailure=yes -L 127.0.0.1:28081:127.0.0.1:18081 ben@<hote-SSH-ENV01>
```
Même hôte et chemin SSH autorisés que pour 28080. URL manuelle http://127.0.0.1:28081/ ; choisir Clavier x2, Commander, capture expurgée : microservices, Catalogue 39b4ad91ef5a, Commandes dd9d0c0ee7b8, 50 EUR. Aucun changement VPN/pare-feu. Garder les deux tunnels pour comparaison. [OBSERVED — déclaration utilisateur] Tunnel 28080 rétabli, deux boutiques accessibles ; preuves A/B, POST interne, stats et capture commande B encore ouvertes, à compléter au replay ; progression CS-04 autorisée sans clôturer CS-03.

### CS-04 — configuration externe sans rebuild
Avant changement :
```bash
docker inspect --format '{{.Name}} ID={{.Id}} Image={{.Image}} State={{.State.Status}}' cloudshop-catalogue cloudshop-commandes
curl -sS --max-time 5 http://127.0.0.1:18081/info
echo
docker stats --no-stream cloudshop-monolith cloudshop-catalogue cloudshop-commandes
```
Si état conforme et services actifs, recréer uniquement Catalogue ; interruption courte volontaire :
```bash
(
  set -e
  test "$(docker inspect --format '{{.Id}}' cloudshop-catalogue | cut -c1-12)" = 39b4ad91ef5a
  test "$(docker inspect --format '{{.Id}}' cloudshop-commandes | cut -c1-12)" = dd9d0c0ee7b8
  test "$(docker image inspect --format '{{.Id}}' cloudshop-catalogue:1.0)" = sha256:ae52b6767306d29aef90201619f0dc1cdae6d67a4edf624b27a2b757884fe54e
  if docker container inspect cloudshop-catalogue-before-config >/dev/null 2>&1; then
    echo 'Backup name already exists; stop'
    exit 1
  fi
  time docker stop cloudshop-catalogue
  docker rename cloudshop-catalogue cloudshop-catalogue-before-config
  time docker run -d --name cloudshop-catalogue --network cloudshop-lab --label training.cloudshop=true -p 127.0.0.1:18081:8080 -e SHOP_MESSAGE='Formation Kubernetes' cloudshop-catalogue:1.0
)
```
Après démarrage :
```bash
docker inspect --format '{{.Name}} ID={{.Id}} Image={{.Image}} State={{.State.Status}}' cloudshop-catalogue cloudshop-catalogue-before-config cloudshop-commandes
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/info
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18081/api/orders
docker logs --tail 5 cloudshop-catalogue
```
Attendu : image Catalogue inchangée ae52b6767306, nouvel ID conteneur, Commandes inchangé dd9d0c0ee7b8, /info shop_message=Formation Kubernetes et POST 200 total 5000. Actualiser navigateur 28081, commander Clavier x2 et capture ; monolithe 28080 inchangé. En cas d'erreur transmettre état avant rollback ; ancien Catalogue conservé, aucun rm. [OBSERVED 24/11] CS-04 critères techniques validés ; capture et mesures à relever.

### CS-05a — préparer une version indépendante
Objectif CLASS/TP : distinguer configuration au lancement (docker run -e, CS-04) et création d'une version d'image (docker build --build-arg). Le code métier est fourni. Le formateur demande : peut-on changer Commandes sans reconstruire ni recréer Catalogue ? Précontrôle PREP :
```bash
cd ~/ambient-it-kubernetes-training/labs/cloudshop
docker ps -a --filter name=cloudshop-commandes
docker image ls --filter reference='cloudshop-commandes:*'
docker inspect --format '{{.Name}} ID={{.Id}} Image={{.Image}} State={{.State.Status}}' cloudshop-catalogue cloudshop-commandes
```
Si services conformes, tag 1.1 absent :
```bash
time docker build --progress=plain -f Dockerfile.commandes --build-arg APP_VERSION=1.1 -t cloudshop-commandes:1.1 .
```
Explication : -f sélectionne le Dockerfile, --build-arg transmet la version à la construction, -t nomme l'image, . est le contexte. --progress=plain et time servent aux mesures PREP. Contrôler :
```bash
docker image inspect cloudshop-commandes:1.0 cloudshop-commandes:1.1 --format 'Tags={{.RepoTags}} ID={{.Id}} Size={{.Size}} User={{.Config.User}}'
docker run --rm --entrypoint cat cloudshop-commandes:1.1 /app/VERSION
```
Le dernier run est un conteneur éphémère de contrôle, sans réseau publié, supprimé par --rm ; il lit le fichier VERSION sans lancer le serveur. Attendu : IDs d'images distincts, VERSION 1.1. Aucun arrêt de service. [OBSERVED 24/11] Tags distincts présents, 1.1 ID c1fdccc8708d, temps de build non fourni ; /app/VERSION=1.1 confirmé par conteneur éphémère. Message v1.1 complet : « Commande simulée acceptée — Merci pour votre commande ». Le remplacement d'un seul conteneur n'est pas une mise à jour sans interruption garantie.

### CS-05b — remplacement indépendant de Commandes
[PREP] Vérifier état initial :
```bash
docker ps -a --filter name=cloudshop-commandes
docker inspect --format '{{.Name}} ID={{.Id}} Image={{.Image}} State={{.State.Status}}' cloudshop-catalogue cloudshop-commandes
docker image ls --filter reference='cloudshop-commandes:*'
```
Continuer seulement si Catalogue d0d399b4fa44 et Commandes dd9d0c0ee7b8 actifs, image 1.1 c1fdccc8708d présente, nom cloudshop-commandes-before-upgrade absent. [CLASS/TP] Arrêter et remplacer uniquement Commandes :
```bash
time docker stop cloudshop-commandes &&
docker rename cloudshop-commandes cloudshop-commandes-before-upgrade &&
time docker run -d --name cloudshop-commandes --network cloudshop-lab --network-alias commandes --label training.cloudshop=true cloudshop-commandes:1.1
```
L'ancien conteneur est conservé pour retour arrière. time relève les durées des commandes, pas la durée exacte de panne. Le même alias DNS permet à Catalogue de conserver son URL interne. Pas de publication de port. Ne pas continuer si une commande échoue ; transmettre l'état. [Validation PREP] :
```bash
docker inspect --format '{{.Name}} ID={{.Id}} Image={{.Image}} State={{.State.Status}}' cloudshop-catalogue cloudshop-commandes cloudshop-commandes-before-upgrade
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/info
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18081/api/orders
```
Attendu : même ID Catalogue, image et configuration Formation Kubernetes ; nouveau conteneur Commandes et image c1fdccc8708d, réponse HTTP 200, total_cents 5000, order_version 1.1, message « Commande simulée acceptée — Merci pour votre commande ». Actualiser navigateur 28081 et commander Clavier x2. Si erreur, inspecter état/logs avant retour arrière : si nouveau conteneur créé, l'arrêter et le renommer sous un nom libre ; renommer ancien conteneur cloudshop-commandes-before-upgrade en cloudshop-commandes et le démarrer, vérifier alias et HTTP. Ne pas supprimer les sauvegardes. [OBSERVED 24/11] CS-05b validé technique et UI, voir journal.

### CS-06 — panne isolée puis reprise
[PREP] Contrôler les IDs actifs :
```bash
docker ps --filter name=cloudshop
docker inspect --format '{{.Name}} ID={{.Id}} State={{.State.Status}}' cloudshop-catalogue cloudshop-commandes
```
Si Catalogue d0d399b4fa44 et Commandes 3112914b58ef actifs, [CLASS/TP] arrêter seulement Commandes :
```bash
time docker stop cloudshop-commandes
```
Actualiser 28081, observer produits, commander Clavier x2 et noter erreur ; 28080 reste disponible. [Validation PREP] :
```bash
for path in / /api/products /health; do
  echo "$path"
  curl -sS --max-time 5 -o /dev/null -w 'HTTP %{http_code} | %{time_total}s\n' "http://127.0.0.1:18081$path"
done
curl -sS --max-time 10 -w '\nHTTP %{http_code} | %{time_total}s\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18081/api/orders
docker inspect --format '{{.Name}} ID={{.Id}} State={{.State.Status}} ExitCode={{.State.ExitCode}} OOMKilled={{.State.OOMKilled}}' cloudshop-catalogue cloudshop-commandes
docker logs --tail 8 cloudshop-catalogue
```
Attendu : trois GET 200, POST 503 avec « Service Commandes indisponible », Catalogue running, Commandes exited. Mesurer temps total curl, pas extrapoler timeout socket. Garder la panne le temps de la preuve seulement ; même si résultat inattendu, rétablir Commandes après collecte :
```bash
time docker start cloudshop-commandes
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18081/api/orders
docker ps --filter name=cloudshop
```
Si démarrage réussi mais première requête échoue, attendre deux secondes et retester une fois ; si échec transmettre état/logs. Attendu POST 200, 5000 centimes, version 1.1, même instance 3112914b58ef ; vérifier navigateur à nouveau. Aucun rm ni changement réseau. [OBSERVED 24/11] Mode dégradé conforme, POST 503 en 21.621 ms ; docker start réussi en 0.673 s. Reprise métier et IDs à confirmer par les commandes de vérification ci-dessus ; ne pas répéter l'arrêt. [OBSERVED] Reprise POST 200, même instance Commandes 1.1, Catalogue non redémarré ; CS-06 critères techniques validés.

### CLASS/TP — répétition formateur (CS-03..06)
```bash
time docker build --build-arg BASE_IMAGE="$BASE_IMAGE" -f Dockerfile.catalogue -t cloudshop-catalogue:1.0 .
time docker build --build-arg BASE_IMAGE="$BASE_IMAGE" -f Dockerfile.commandes -t cloudshop-commandes:1.0 .
time docker build --build-arg BASE_IMAGE="$BASE_IMAGE" --build-arg APP_VERSION=1.1 -f Dockerfile.commandes -t cloudshop-commandes:1.1 .
docker network create --label training.cloudshop=true cloudshop-lab
docker run -d --name cloudshop-commandes --network cloudshop-lab --network-alias commandes --label training.cloudshop=true cloudshop-commandes:1.0
docker run -d --name cloudshop-catalogue --network cloudshop-lab --label training.cloudshop=true -p 127.0.0.1:18081:8080 cloudshop-catalogue:1.0
docker exec cloudshop-catalogue python -c 'import socket; print(socket.gethostbyname("commandes"))'
curl --fail --max-time 5 http://127.0.0.1:18081/api/products
curl --fail --max-time 5 -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' http://127.0.0.1:18081/api/orders
```
Comparer aussi entrées invalides P99 (404), quantité 0 ou true (400) en A/B. Mesurer le timeout en panne. Recréer Catalogue seul avec -e SHOP_MESSAGE='Formation Kubernetes' et mêmes arguments ; comparer image ID avant/après. Ensuite enregistrer ID du conteneur Catalogue et remplacer uniquement Commandes par 1.1 (même nom, alias, réseau, label) ; vérifier nouveau message et total inchangé. Arrêter Commandes, tester page/produits/health 200, commande 503, puis redémarrer et vérifier succès. Les commandes détaillées seront reprises une par une au moment des micro-tests. Pas de retry automatique dans l'application. Timeout socket 2 s ; mesurer le délai total (DNS/OS peuvent affecter la borne).

### CS-07a — préparation registre privé local (PREP)
[PROPOSAL] Distribution 3, port loopback 15000, TLS avec CA de lab et htpasswd bcrypt ; pas de modification de daemon.json, pas de service de production. Références : https://distribution.github.io/distribution/about/deploying/ ; https://docs.docker.com/engine/security/certificates/. Le registre local isolé n'est pas encore authentifié ni directement utilisable depuis les nœuds k3d. Déploiement et tests autorisation/refus/push/pull à définir après précontrôle. Aucun secret dans Git. Sur ENV-01 :
```bash
docker ps -a --filter name=cloudshop-registry
docker volume ls --filter name=cloudshop-registry
ss -lntH 'sport = :15000'
command -v openssl
command -v htpasswd || echo 'htpasswd absent'
df -h /
docker image ls registry
test ! -e "$HOME/.cloudshop-registry" && echo REGISTRY_DIR_FREE
test ! -e /etc/docker/certs.d/127.0.0.1:15000 && echo REGISTRY_CERT_DIR_FREE
```
Si pas de collision et image registry:3 absente, télécharger :
```bash
time docker pull registry:3
docker image inspect registry:3 --format 'ID={{.Id}} Digests={{.RepoDigests}} Architecture={{.Architecture}} Size={{.Size}}'
```
Si image présente, ne pas écraser le tag : inspect seulement. Attendre sorties, fixer le digest, préparer TLS et authentification dans un dossier hors dépôt. Pull public déjà testé avec Python ; cette préparation est hors classe. Les manipulations tag/push/pull sont CLASS/TP après préparation du registre.

### CS-07b — fichiers TLS et authentification (PREP)
[OBSERVED] registry:3 téléchargée, digest sha256:82f6ff4a7f982960c8aa51617fea3aabc485df6e55cce80d22deb1de36f1bc3c, à utiliser pour le lancement. Précontrôles non communiqués. Si htpasswd absent, installer uniquement apache2-utils sur ENV-01 (`sudo apt-get install --no-install-recommends apache2-utils` ; actualiser index si nécessaire). Sur Bash, contrôles intégrés avant toute création :
```bash
(
  set -e
  umask 077
  command -v openssl
  command -v htpasswd
  test -z "$(docker ps -aq --filter name=cloudshop-registry)"
  test -z "$(docker volume ls -q --filter name=cloudshop-registry)"
  test -z "$(ss -lntH 'sport = :15000')"
  test ! -e /etc/docker/certs.d/127.0.0.1:15000
  mkdir "$HOME/.cloudshop-registry"
  cd "$HOME/.cloudshop-registry"
  mkdir tls auth

  openssl req -x509 -newkey rsa:3072 -nodes -sha256 -days 90 \
    -keyout ca.key -out ca.crt -subj '/CN=CloudShop Lab CA' \
    -addext 'basicConstraints=critical,CA:TRUE' \
    -addext 'keyUsage=critical,keyCertSign,cRLSign'

  openssl req -new -newkey rsa:2048 -nodes \
    -keyout tls/registry.key -out registry.csr -subj '/CN=127.0.0.1'

  openssl x509 -req -in registry.csr -CA ca.crt -CAkey ca.key \
    -CAcreateserial -out tls/registry.crt -days 30 -sha256 \
    -extfile <(printf 'basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature,keyEncipherment\nextendedKeyUsage=serverAuth\nsubjectAltName=IP:127.0.0.1\n')

  htpasswd -Bc auth/htpasswd cloudshop

  openssl verify -CAfile ca.crt -verify_ip 127.0.0.1 tls/registry.crt
  echo REGISTRY_SECURITY_FILES_READY
)
```
Choisir un mot de passe fictif unique, saisir localement au prompt htpasswd, ne pas communiquer ni afficher les fichiers secrets. En cas d'erreur ne pas rejouer le bloc sur dossier partiellement créé ; transmettre uniquement erreur expurgée. Attendu tls/registry.crt: OK et REGISTRY_SECURITY_FILES_READY. CA durée 90 jours, certificat 30 jours (lab), CA privée hors montage TLS. Étape suivante : installer CA dédiée /etc/docker/certs.d/127.0.0.1:15000/ca.crt et lancer registre par digest, port loopback, authentification et tests réseau ; non exécuté. Sources officielles https://distribution.github.io/distribution/about/deploying/ et https://distribution.github.io/distribution/about/configuration/ et https://docs.docker.com/engine/security/certificates/.

### CS-07c — démarrage et accès privé (PREP)
[OBSERVED] CS-07b fichiers générés et certificat validé. Sur ENV-01 uniquement, contrôler collisions et installer CA dédiée puis lancer :
```bash
(
  set -e
  test -z "$(docker ps -aq --filter name=cloudshop-registry)"
  test -z "$(docker volume ls -q --filter name=cloudshop-registry)"
  test -z "$(ss -lntH 'sport = :15000')"
  test ! -e /etc/docker/certs.d/127.0.0.1:15000
  sudo install -D -m 0644 "$HOME/.cloudshop-registry/ca.crt" /etc/docker/certs.d/127.0.0.1:15000/ca.crt
  docker volume create --label training.cloudshop=true cloudshop-registry-data
  time docker run -d --name cloudshop-registry --label training.cloudshop=true \
    -p 127.0.0.1:15000:5000 \
    --mount type=volume,source=cloudshop-registry-data,target=/var/lib/registry \
    --mount "type=bind,source=$HOME/.cloudshop-registry/tls,target=/certs,readonly" \
    --mount "type=bind,source=$HOME/.cloudshop-registry/auth,target=/auth,readonly" \
    -e REGISTRY_HTTP_TLS_CERTIFICATE=/certs/registry.crt \
    -e REGISTRY_HTTP_TLS_KEY=/certs/registry.key \
    -e REGISTRY_AUTH=htpasswd \
    -e REGISTRY_AUTH_HTPASSWD_REALM='CloudShop Lab' \
    -e REGISTRY_AUTH_HTPASSWD_PATH=/auth/htpasswd \
    registry@sha256:82f6ff4a7f982960c8aa51617fea3aabc485df6e55cce80d22deb1de36f1bc3c
)
```
Aucune modification de daemon.json, aucun redémarrage Docker. Les fichiers privés restent hors Git, seule la CA publique est copiée dans certs.d, pas de clé CA dans le conteneur. Le volume est dédié au registre. Si erreur, ne pas répéter le bloc : inspecter l'état et conserver les ressources.
```bash
docker ps -a --filter name=cloudshop-registry
curl --cacert "$HOME/.cloudshop-registry/ca.crt" --max-time 5 -sS -w '\nHTTP %{http_code}\n' https://127.0.0.1:15000/v2/
curl --cacert "$HOME/.cloudshop-registry/ca.crt" --max-time 10 -sS --user cloudshop -w '\nHTTP %{http_code}\n' https://127.0.0.1:15000/v2/
```
Attendu : conteneur Up, port loopback 15000, TLS validé, 401 sans identifiant, 200 avec authentification interactive. Le dernier curl demande le mot de passe ; ne pas le communiquer. En cas de problème transmettre les erreurs et état, sans clés ni hashes. Pas de -k. La CA installée est limitée au registre ; pas de modification de confiance système globale. Ensuite CS-07d docker login/tag/push/pull avec contrôle digest ; pas encore exécuté. Registre non joignable directement par les nodes k3d via leur loopback.

### CS-07d — publication et récupération du monolithe
[OBSERVED] CS-07c TLS et refus/autorisation 401/200 confirmés. [PREP] Vérifier état et absence de collisions :
```bash
docker ps --filter name=cloudshop-registry
docker image ls --filter reference='cloudshop-monolith:1.0'
docker image ls --filter reference='127.0.0.1:15000/*'
test ! -e "$HOME/.cloudshop-registry/docker-client" && echo CLIENT_CONFIG_FREE
```
Si registre actif, source monolithe présente, aucun tag cible et CLIENT_CONFIG_FREE, exécuter :
```bash
(
  set -e
  umask 077
  export DOCKER_CONFIG="$HOME/.cloudshop-registry/docker-client"
  mkdir "$DOCKER_CONFIG"
  REGISTRY=127.0.0.1:15000
  SOURCE=cloudshop-monolith:1.0
  TARGET="$REGISTRY/$SOURCE"
  test "$(docker image inspect --format '{{.Id}}' "$SOURCE" | cut -c1-19)" = sha256:7d02baff8247
  if docker image inspect "$TARGET" >/dev/null 2>&1; then
    echo 'Target tag already exists; stop'
    exit 1
  fi
  docker login "$REGISTRY" --username cloudshop
  trap 'docker logout "$REGISTRY" >/dev/null 2>&1 || true' EXIT
  docker tag "$SOURCE" "$TARGET"
  time docker push "$TARGET"
  docker image rm "$TARGET"
  time docker pull "$TARGET"
  docker image inspect "$SOURCE" "$TARGET" --format 'Tags={{.RepoTags}} ID={{.Id}} Digests={{.RepoDigests}}'
  docker logout "$REGISTRY"
  trap - EXIT
)
```
CLASS/TP : login, tag, push, pull, logout sont les commandes essentielles ; les contrôles, config CLI isolée, time, trap et retrait ciblé de tag servent au protocole de répétition. Saisir le mot de passe uniquement au prompt. Le retrait du tag qualifié ne supprime pas le tag source ni les couches utilisées. Attendu : push/pull réussis, même ID local, digest distant identique dans sorties push/pull ; logout. Pull avec cache ne démontre pas un téléchargement complet depuis un hôte neuf. En cas d'échec, transmettre l'erreur expurgée ; ne pas rejouer aveuglément le bloc (dossier/tag possiblement créés). Ne jamais afficher le fichier config.json. Aucun changement conteneurs ou production. Ensuite préparer les autres images et distribution k3d distincte.

### CS-07e — publication des images microservices (PREP)
[OBSERVED] CS-07d validé, push/pull du monolithe, digest identique, logout. Préparer les trois autres images dans le même registre de lab, sans arrêter de conteneur. Ne pas publier en dehors de ENV-01. Réutiliser le dossier CLI dédié existant et saisir le mot de passe au prompt :
```bash
(
  set -e
  umask 077
  export DOCKER_CONFIG="$HOME/.cloudshop-registry/docker-client"
  REGISTRY=127.0.0.1:15000
  for image in cloudshop-catalogue:1.0 cloudshop-commandes:1.0 cloudshop-commandes:1.1; do
    docker image inspect "$image" --format 'Tags={{.RepoTags}} ID={{.Id}}'
    if docker image inspect "$REGISTRY/$image" >/dev/null 2>&1; then
      echo "Target exists: $REGISTRY/$image"
      exit 1
    fi
  done
  docker login "$REGISTRY" --username cloudshop
  trap 'docker logout "$REGISTRY" >/dev/null 2>&1 || true' EXIT
  for image in cloudshop-catalogue:1.0 cloudshop-commandes:1.0 cloudshop-commandes:1.1; do
    docker tag "$image" "$REGISTRY/$image"
    time docker push "$REGISTRY/$image"
  done
  docker image ls --filter reference='127.0.0.1:15000/*'
  docker logout "$REGISTRY"
  trap - EXIT
)
```
Attendu : trois push avec digests, quatre références registry (monolithe, catalogue et deux versions commandes). Aucun retrait de tag nécessaire ; vérifier absence de collision avant de commencer, ne pas rejouer en cas d'échec. Logout et aucune valeur secrète dans les sorties. Les commandes répétitives sont PREP ; une publication complète a déjà été démontrée pour le TP. La distribution k3d n'est pas validée par cette opération.

### CS-09a — mesure instantanée et inventaire avant reset (PREP)
[OBSERVED] CS-07e publication des quatre images terminée, digests et durées dans journal. Avant toute mutation, relever :
```bash
nproc
free -h
df -h /
docker system df
docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.MemPerc}}' cloudshop-monolith cloudshop-catalogue cloudshop-commandes cloudshop-registry cloudshop-monolith-routefix
docker ps -a --filter label=training.cloudshop=true --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}'
docker network ls --filter label=training.cloudshop=true
docker volume ls --filter label=training.cloudshop=true
```
Commandes en lecture seule. docker system df = agrégats de tout le moteur, docker stats = échantillon ponctuel ciblé, pas un pic. Candidat routefix et registre sont des surcoûts PREP séparés, pas le minimum applicatif. Inventaire inclut anciens conteneurs et volume registre ; garder toutes les ressources jusqu'à proposition de reset explicite. Les mesures de replay et du cluster/observabilité restent à faire ; aucune demande de dimensionnement VM fondée sur ces seuls chiffres.

### CS-08a — contrôle avant accord de reset (PREP)
[OBSERVED] CS-09a inventaire et stats ponctuelles consignés. Trois sauvegardes Exited(137) ; ne pas assimiler à OOM sans preuve. Code Python PID1 sans traitement SIGTERM explicite ; hypothèse de stop forcé à contrôler. Lecture seule :
```bash
docker inspect --format '{{.Name}} ID={{.Id}} State={{.State.Status}} Exit={{.State.ExitCode}} OOM={{.State.OOMKilled}} StopSignal={{.Config.StopSignal}} Label={{index .Config.Labels "training.cloudshop"}}' cloudshop-monolith-before-routefix cloudshop-catalogue-before-config cloudshop-commandes-before-upgrade cloudshop-monolith cloudshop-catalogue cloudshop-commandes cloudshop-monolith-routefix
docker network inspect cloudshop-lab --format '{{range .Containers}}{{println .Name .IPv4Address}}{{end}}'
```
Proposition à valider avant écriture : préserver registre/volume/fichiers TLS/CA, images et trois sauvegardes arrêtées ; reset ciblé des conteneurs applicatifs actifs et réseau selon membres constatés, puis replay chronométré. Si réseau encore requis par sauvegardes, conserver ou utiliser réseau de replay isolé après accord ; noter si reset réseau non démontré. Aucun rm/prune/arrêt à cette étape. Ne pas corriger l'application ni modifier tags déjà publiés sur simple hypothèse.

### CS-08b — périmètre de reset approuvé, exécution à vérifier
[OBSERVED 24/11] Trois sauvegardes Exit=137/OOM=false/StopSignal vide ; deux endpoints actifs cloudshop-lab (Commandes et Catalogue), pas de preuve de la cause exacte du signal. [PROPOSAL] Après accord explicite, contrôler IDs/labels, arrêter et supprimer uniquement cloudshop-monolith, cloudshop-catalogue, cloudshop-commandes, cloudshop-monolith-routefix ; conserver les trois sauvegardes arrêtées, registre, volume, CA/TLS et toutes les images/tags. Retirer/recréer uniquement cloudshop-lab si aucune référence restante ; si références de sauvegardes ou échec, ne pas forcer ni déconnecter les sauvegardes, proposer autre réseau de replay. Mesurer stop/reset/recréation, rejouer et compléter preuves. [DECISION 24/11] Accord du formateur sur le périmètre reçu. [PREPARED] Exécuter sur ENV-01 uniquement, en Bash :
```bash
(
  set -e
  names=(cloudshop-monolith cloudshop-catalogue cloudshop-commandes cloudshop-monolith-routefix)
  ids=(560ffe69779f d0d399b4fa44 3112914b58ef 057b433f9b8f)
  for i in "${!names[@]}"; do
    name="${names[$i]}"
    expected="${ids[$i]} true running 0"
    actual=$(docker inspect --type container --format '{{slice .Id 0 12}} {{index .Config.Labels "training.cloudshop"}} {{.State.Status}} {{len .Mounts}}' "$name")
    printf '%s: %s\n' "$name" "$actual"
    if [ "$actual" != "$expected" ]; then
      echo "Unexpected state: stop before reset"
      exit 1
    fi
  done
  time docker stop "${names[@]}"
  time docker rm "${names[@]}"
  docker ps -a --filter label=training.cloudshop=true
  docker network inspect cloudshop-lab --format 'Endpoints={{len .Containers}}'
)
```
Contrôles sur toutes les cibles avant mutation. Le stop est volontaire, rm sans -f/-v retire seulement les quatre conteneurs et leurs couches inscriptibles ; reconstruction possible depuis images préservées. Aucun stockage applicatif persistant prévu, mounts absents exigés. Attendu : registry actif et trois sauvegardes arrêtées, réseau avec 0 endpoint. Si état divergent/erreur, ne pas rejouer aveuglément. Réseau non modifié : vérifier références des sauvegardes avant suite. Aucun prune ni suppression de volume. CS-08 global ouvert, pas de preuve d'exécution à ce stade.

### CS-08c — vérifier les références réseau avant replay (PREP)
[OBSERVED] CS-08b suppression ciblée réussie, stop 13.790 s, rm 1.016 s, registry et trois sauvegardes préservés, zéro endpoint actif. Lecture seule :
```bash
docker inspect --format '{{.Name}} Mode={{.HostConfig.NetworkMode}} Networks={{range $name, $net := .NetworkSettings.Networks}}{{$name}}={{$net.NetworkID}} {{end}}' cloudshop-catalogue-before-config cloudshop-commandes-before-upgrade cloudshop-monolith-before-routefix

docker network inspect cloudshop-lab --format 'ID={{.Id}} Endpoints={{len .Containers}} Label={{index .Labels "training.cloudshop"}}'
```
Si les sauvegardes référencent cloudshop-lab, ne pas supprimer ce réseau ni modifier les sauvegardes ; proposer réseau de replay distinct. Si aucune référence et label conforme, retrait/recréation ciblés dans le périmètre approuvé. Attendre sorties avant mutation. Aucun nouveau stop/rm. Le reset complet et le replay ne sont pas encore validés.

### CS-08d — reconstruction depuis images préparées (PREP)
[OBSERVED] CS-08c confirme références des deux sauvegardes au réseau cloudshop-lab. Préserver réseau original et sauvegardes ; utiliser un bridge neuf cloudshop-replay. Ce choix ne démontre pas la suppression du réseau original. Contrôles avant mutation et reconstruction sur ENV-01 :
```bash
(
  set -e
  for name in cloudshop-monolith cloudshop-catalogue cloudshop-commandes; do
    if docker container inspect "$name" >/dev/null 2>&1; then
      echo "Container exists: $name"
      exit 1
    fi
  done
  if docker network inspect cloudshop-replay >/dev/null 2>&1; then
    echo "Replay network already exists"
    exit 1
  fi
  test -z "$(ss -lntH 'sport = :18080 or sport = :18081')"
  test "$(docker image inspect -f '{{slice .Id 7 19}}' cloudshop-monolith:1.0)" = 7d02baff8247
  test "$(docker image inspect -f '{{slice .Id 7 19}}' cloudshop-catalogue:1.0)" = ae52b6767306
  test "$(docker image inspect -f '{{slice .Id 7 19}}' cloudshop-commandes:1.0)" = 071ef0b65449

  time docker network create --driver bridge --label training.cloudshop=true cloudshop-replay
  time docker run -d --pull=never --name cloudshop-monolith --label training.cloudshop=true -p 127.0.0.1:18080:8080 cloudshop-monolith:1.0
  time docker run -d --pull=never --name cloudshop-commandes --network cloudshop-replay --network-alias commandes --label training.cloudshop=true cloudshop-commandes:1.0
  time docker run -d --pull=never --name cloudshop-catalogue --network cloudshop-replay --label training.cloudshop=true -p 127.0.0.1:18081:8080 cloudshop-catalogue:1.0
  docker ps --filter label=training.cloudshop=true
  docker network inspect cloudshop-replay --format '{{range .Containers}}{{println .Name .IPv4Address}}{{end}}'
)
``
Attendu : registry et trois nouveaux conteneurs actifs, deux endpoints sur cloudshop-replay, aucun changement sur sauvegardes/ancien réseau. Repartir des versions 1.0, config Catalogue par défaut ; pas de candidat routefix ni rebuild. Les temps de commandes ne prouvent pas la disponibilité HTTP. Si erreur, ne pas rejouer aveuglément. Vérifier ensuite équivalence A/B, cas invalides, config, upgrade et panne/reprise, mesures ciblées. CS-08d non exécuté à la rédaction.

### CS-08e — équivalence fonctionnelle après reconstruction (PREP)
[OBSERVED] CS-08d nouveaux IDs et endpoints, 3 conteneurs 1.0 actifs ; registry inchangé. Temps create/run non transmis. Tests de validation (pas de stockage de commandes) :
```bash
(
  set -e
  for port in 18080 18081; do
    echo "=== PORT $port ==="
    base="http://127.0.0.1:$port"
    for path in /health /info '/api/products?probe=1'; do
      echo "GET $path"
      curl -sS --max-time 5 -w '\nHTTP %{http_code} time=%{time_total}s\n' "$base$path"
    done
    for payload in '{"product_id":"P01","quantity":2}' '{"product_id":"P99","quantity":2}' '{"product_id":"P01","quantity":0}' '{"product_id":"P01","quantity":true}'; do
      echo "POST $payload"
      curl -sS --max-time 5 -H 'Content-Type: application/json' -d "$payload" -w '\nHTTP %{http_code} time=%{time_total}s\n' "$base/api/orders?probe=1"
    done
  done
  docker exec cloudshop-catalogue python -c 'import socket,urllib.request; print("DNS:",socket.gethostbyname("commandes")); print(urllib.request.urlopen("http://commandes:8080/health",timeout=3).read().decode())'
  docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}' cloudshop-monolith cloudshop-catalogue cloudshop-commandes cloudshop-registry
)
```
Attendu pour chaque port : GET 200, catalogue trois produits, message par défaut, POST nominal 200/5000/version 1.0 ; instance de réponse monolithe 8ad0126f92ef ou Commandes b6fb14828a02 selon architecture ; POST P99 404, quantité 0 et booléenne 400 ; DNS commandes 172.19.0.2, health interne ok. Comparer sorties, curl time_total n'est pas un benchmark ; stats ponctuelles pas un pic. Exécution non observée. Aucun arrêt ni suppression à cette étape.

### CS-08f — replay configuration externe Catalogue (PREP)
[OBSERVED] CS-08e 14/14 HTTP et DNS conformes, stats consignées. Le TP CLASS correspondant utilise docker stop/rename/run -e et inspect ; les contrôles, noms de sauvegarde et chronométrages relèvent de PREP. Rejouer avec réseau cloudshop-replay, sans modifier les sauvegardes précédentes ni l'image. Exécuter le bloc une seule fois, sans recopier le prompt :
```bash
(
  set -e
  test "$(docker inspect --type container -f '{{slice .Id 0 12}} {{index .Config.Labels "training.cloudshop"}} {{.State.Status}} {{len .Mounts}}' cloudshop-catalogue)" = '83cfd4437853 true running 0'
  test "$(docker image inspect -f '{{.Id}}' cloudshop-catalogue:1.0)" = 'sha256:ae52b6767306d29aef90201619f0dc1cdae6d67a4edf624b27a2b757884fe54e'
  if docker container inspect cloudshop-catalogue-replay-before-config >/dev/null 2>&1; then
    echo 'Backup name already exists'
    exit 1
  fi
  time docker stop cloudshop-catalogue
  docker inspect -f 'Exit={{.State.ExitCode}} OOM={{.State.OOMKilled}}' cloudshop-catalogue
  docker rename cloudshop-catalogue cloudshop-catalogue-replay-before-config
  time docker run -d --pull=never --name cloudshop-catalogue --network cloudshop-replay --label training.cloudshop=true -p 127.0.0.1:18081:8080 -e SHOP_MESSAGE='Formation Kubernetes' cloudshop-catalogue:1.0
  docker inspect -f '{{.Name}} ID={{.Id}} Image={{.Image}} State={{.State.Status}}' cloudshop-catalogue cloudshop-catalogue-replay-before-config cloudshop-commandes
  curl -sS --max-time 5 -w '\nHTTP %{http_code} time=%{time_total}s\n' http://127.0.0.1:18081/info
  curl -sS --max-time 5 -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code} time=%{time_total}s\n' http://127.0.0.1:18081/api/orders
)
```
Attendu : même image Catalogue, nouvelle instance, message Formation Kubernetes, commandes 1.0 instance b6fb14828a02 inchangée, HTTP 200/5000. Mesurer stop/run (pas disponibilité métier), relever Exit/OOM. Si échec, transmettre état ; rollback par arrêt/renommage de la nouvelle instance pour libérer le nom, puis restauration du nom et redémarrage de la sauvegarde de replay, après contrôle. Aucun rm ni changement sur registry. Non exécuté à la rédaction.

### État de passage vers conception J1-AM (24/11)
[OBSERVED] CS-08f validé, Catalogue 39fae9909871, Formation Kubernetes, même image, Commandes b6fb14828a02 version 1.0, POST 200/5000 ; stop 11.465 s Exit137 OOM=false, run 2.215 s. [PROPOSAL] Ne pas continuer immédiatement les replays redondants CS-05/06 déjà prouvés ; reporter les preuves restantes à la répétition ciblée du scénario de classe. CS-08/09 restent partiels, pas de PASS global. Conserver l'environnement actuel et sauvegardes. Voir dossier de conception J1-AM ; aucune nouvelle commande à exécuter maintenant.

### Mesures et reset (CS-08/09)
Avant/pendant/après : free -h, df -h /, docker stats --no-stream --format '{{.Name}} {{.CPUPerc}} {{.MemUsage}}', docker image ls, time, docker inspect ciblé. Échantillons instantanés ≠ pic ; enregistrer fréquence et charge de mesure lors du replay. Ne pas extrapoler J3. Reset seulement après accord, confirmer les labels par inspect :
```bash
docker ps -a --filter label=training.cloudshop=true
docker network ls --filter label=training.cloudshop=true
```
Supprimer explicitement les trois conteneurs CloudShop après contrôle des noms/labels, puis le réseau dédié après vérification qu'il est vide. Conserver les images pour répétition ou retirer uniquement les tags de ce lab avec accord ; pas de prune, pas de suppression de volumes ou de cluster. Mesurer reset puis refaire depuis état documenté. Aucun résultat observé à la rédaction.
