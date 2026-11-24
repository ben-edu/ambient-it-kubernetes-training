# CloudShop — journal ENV-01, J1-AM

[DECISION 2026-11-24] Architecture v0.1 approuvée. [Prototype](../labs/cloudshop/README.md) PREPARED ; aucun test CS exécuté, baseline PREP-00 validée après correction, aucun PASS CS. [Spécification](../docs/architecture/CLOUDSHOP_J1_AM_SPEC.md).

| ID | Statut | Preuve |
|---|---|---|
| PREP-00 | EXECUTED_PASS | 24/11 : collision 18080 corrigée, deux ports libres après contrôle ; historique ci-dessous |
| CS-01 | PREPARED | CS-01a/b API et UI nominales validées ; régression query string et distribution image ouvertes |
| CS-02 | PREPARED | Aucune |
| CS-03 | PREPARED | Aucune |
| CS-04 | PREPARED | Aucune |
| CS-05 | PREPARED | Aucune |
| CS-06 | PREPARED | Aucune |
| CS-07 | PREPARED | Aucune |
| CS-08 | PREPARED | Aucune |
| CS-09 | PREPARED | Aucune |
| CS-10 | PREPARED | Aucune |

Pour chaque micro-action : date, machine confirmée, révision Git, versions, commande exacte, effet et rollback, résultat attendu/réel (expurgé), durée, ressources, décision et prochaine étape. Les tests de registre et accès restent à préciser ; ne pas assimiler le code rédigé à un test. Les champs actual_* du calendrier restent null.

## PREP-00 — observation 2026-11-24 00:42:47 CET
[OBSERVED] Sorties utilisateur ENV-01 (hostname k3s, Debian 12), protocole [PREP-00](../labs/cloudshop/README.md), révision de préparation 32064a7ad9c6aa614f5c71579465b05913812f7e (checkout sur VM non vérifié). Lecture seule, aucun rollback nécessaire.
- 2 vCPU, RAM 7.8 GiB total, 485 MiB used, 7.3 GiB available ; swap 974 MiB, 0 utilisé ; / 97 G, 2.7 G utilisés, 90 G disponibles (3 %).
- Docker client/serveur 29.10.0 ; sortie docker ps -a vide ; seule image listée hello-world:latest (25.9 kB), ce qui ne prouve pas son exécution ; réseaux bridge/host/none uniquement.
- git /usr/bin/git et curl /usr/bin/curl disponibles.
- ss : LISTEN 0 5 127.0.0.1:18080 0.0.0.0:* ; aucune ligne pour 18081. Critère ports libres non satisfait, identité du processus inconnue. Pas de conflit de nom CloudShop observé. PREP-00 EXECUTED_FAIL (collision port uniquement), aucun test officiel CS exécuté. Durée de contrôle non mesurée.
[OPEN] PREP-00a diagnostic lecture seule : `sudo ss -lntp 'sport = :18080'`. Identifier processus propriétaire avant décision ; ne rien arrêter/supprimer. Si port légitimement occupé, choisir port de remplacement libre et mettre à jour spécification/protocole avant run. Attendre sortie expurgée, aucune installation ni accès Git/pull/build à cette étape.

## PREP-00a — identification du listener (24/11/2026)
[OBSERVED] Sortie utilisateur `sudo ss -lntp 'sport = :18080'` : LISTEN 127.0.0.1:18080, processus python3, PID 44979, fd 3. Identification du listener réussie ; collision PREP-00 non résolue. Aucun arrêt ni changement. [OPEN] PREP-00b : `ps -p 44979 -o pid,ppid,user,etime,args` et `sudo readlink -f /proc/44979/cwd` (lecture seule, expurger secrets éventuels) pour identifier script et répertoire. Hypothèse ancien démonstrateur non confirmée. Attendre sorties avant décision.

## PREP-00b — identification du script (24/11/2026)
[OBSERVED] Sorties utilisateur : PID 44979, PPID 1, utilisateur du lab, elapsed 05:49:43, `/usr/bin/python3 /home/<lab-user>/demo.py _serve monolith`, cwd `/home/<lab-user>`. Ancien démonstrateur monolithe écarté du parcours actuel, et non CloudShop. [PROPOSAL] PREP-00c : arrêt ciblé par `kill -TERM 44979`, `sleep 2`, puis `ps -p 44979 -o pid,args` et `sudo ss -lntp '( sport = :18080 or sport = :18081 )'`. Aucun fichier supprimé ; retour arrière possible en relançant l'ancien démonstrateur si nécessaire, non prévu dans le parcours. Attendre preuve d'arrêt et de libération des ports ; aucun arrêt encore observé, PREP-00 reste non validé. Ne pas arrêter d'autre processus.

## PREP-00c — correction et recontrôle (24/11/2026)
[OBSERVED] L'utilisateur a exécuté `kill -TERM 44979`, `sleep 2`, `ps -p 44979 -o pid,args` et `sudo ss -lntp '( sport = :18080 or sport = :18081 )'`. Les deux dernières sorties ne contiennent que leurs en-têtes : ancien PID absent et aucun listener sur les deux ports au moment du contrôle. Aucun fichier ni image supprimé par ces commandes. Collision résolue ; PREP-00 EXECUTED_PASS après correction, historique initial EXECUTED_FAIL conservé. Aucun CS exécuté. Horodatage précis et durée totale non fournis.
[PROPOSAL] PREP-01a : vérifier accès Git HTTPS existant sans invite ni écriture locale : `GIT_TERMINAL_PROMPT=0 git ls-remote --exit-code https://github.com/ben-edu/ambient-it-kubernetes-training.git refs/heads/main`. Attendu : SHA suivi de refs/heads/main. Si authentification indisponible, choisir accès autorisé ou transfert d'archive ; ne jamais transmettre de jeton. Attendre résultat avant clone dans répertoire neuf, puis pull et verrouillage du digest de base.

## PREP-01a — accès HTTPS (24/11/2026)
[OBSERVED] Sortie utilisateur : `fatal: could not read Username for 'https://github.com': terminal prompts disabled`. PREP-01a EXECUTED_FAIL : aucune authentification HTTPS utilisable pour ce test ; aucun clone, pull ou build observé. [PROPOSAL] PREP-01b : créer une clé SSH ED25519 dédiée sur ENV-01 sans écraser une clé existante, puis ajouter uniquement la clé publique comme Deploy Key en lecture seule dans les paramètres de ce dépôt. Vérifier l'empreinte du serveur GitHub via https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints avant toute acceptation. Tester ensuite `GIT_SSH_COMMAND="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes" git ls-remote --exit-code git@github.com:ben-edu/ambient-it-kubernetes-training.git refs/heads/main`. Aucun secret dans Git/chat ; révocation de la Deploy Key à la fin du lab. Pas de modification des clés personnelles ni de la visibilité du dépôt. Aucun test CS exécuté.

## PREP-01b — accès SSH (24/11/2026)
[OBSERVED] ls-remote SSH a renvoyé `6b63263685a4d5b71d9648dea050201c4b7690b0 refs/heads/main`. Clé d'hôte ED25519 acceptée et ajoutée à known_hosts ; empreinte observée `SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU` conforme à la documentation GitHub vérifiée le 24/11 : https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints. PREP-01b EXECUTED_PASS pour lecture SSH ; restriction écriture prévue mais non testée, aucun secret archivé. [PROPOSAL] PREP-01c : cloner main dans $HOME/ambient-it-kubernetes-training (répertoire neuf ; si présent, arrêter sans modifier). Commande : `git -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" clone --branch main --single-branch git@github.com:ben-edu/ambient-it-kubernetes-training.git "$HOME/ambient-it-kubernetes-training"`. Puis depuis le clone : `git rev-parse HEAD`, `git status --short`, `ls -la labs/cloudshop`. Attendu : révision identifiée, arbre propre, trois Dockerfiles et app présents. Aucun build avant preuve.

## PREP-01c — checkout source (24/11/2026)
[OBSERVED] Depuis le répertoire local `~/ambient-it-kubernetes-training`, `git rev-parse HEAD` = `5597a3c5ebdeec0bd7b7c2c45fbb5dd852fb211b` (révision publiée), `git status --short` sans ligne ; `ls -la labs/cloudshop` montre app/, Dockerfile.catalogue (200 octets), Dockerfile.commandes (309), Dockerfile.monolith (245), .dockerignore (48), README.md (9488), dates affichées 24/11 00:57. PREP-01c EXECUTED_PASS. Durée du clone non fournie. Aucun build ni CS exécuté. [PROPOSAL] PREP-01d : pull public de la base et mesure : `cd ~/ambient-it-kubernetes-training/labs/cloudshop; time docker pull python:3.12-slim-bookworm; docker image inspect python:3.12-slim-bookworm --format 'Digest={{index .RepoDigests 0}} Architecture={{.Architecture}} ID={{.Id}} Size={{.Size}}'; docker image ls; df -h /`. Écriture limitée au stockage Docker ; relever digest, architecture, ID, taille, durée et disque. Attendre preuve avant build ; rollback éventuel retrait du tag de base si inutilisé et après accord.

## PREP-01d — pull public et verrou de base (24/11/2026)
[OBSERVED] ENV-01, checkout 5597a3c5ebdeec0bd7b7c2c45fbb5dd852fb211b : `time docker pull python:3.12-slim-bookworm` réussi, real 11.568 s, user 0.021 s, sys 0.011 s. Inspect : RepoDigest python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df, architecture amd64, ID sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df, Size=185286409 octets. docker image ls : 188 MB disk usage, 47.9 MB content size ; hello-world toujours présent. df / : 97 G total, 2.9 G used, 90 G disponibles, 4 %. Valeurs arrondies de df, pas de delta exact imputé à l'image. PREP-01d EXECUTED_PASS. Pull public documenté pour CS-07 ; registre privé et CS complets non validés.
[DECISION] Base verrouillée par RepoDigest observé dans le protocole pour les builds du prototype amd64 ; distinguer tag et digest. [PROPOSAL] PREP-01e : vérifier absence du tag cloudshop-monolith:1.0, puis build avec digest fixé, chronométrage et inspect ID/taille. Aucun conteneur démarré. Retour arrière : retrait ciblé du tag neuf si nécessaire après accord ; pas de prune. Attendre sortie avant run.

## PREP-01e — premier build monolithe (24/11/2026)
[OBSERVED] ENV-01, checkout 5597a3c5ebdeec0bd7b7c2c45fbb5dd852fb211b, build avec BASE_IMAGE=python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df, Dockerfile.monolith et tag cloudshop-monolith:1.0 : 8/8 FINISHED, BuildKit 20.6 s, real 21.071 s, user 0.151 s, sys 0.076 s, contexte 10.75 kB. Image ID sha256:c53d1e75f28531c26acca031d2c1b94ddef1c42cd18fbc11d9b79d0929d06f20, amd64, Size=185328518 octets, User=10001:10001 ; docker image ls : disk usage 185 MB, content size 45.3 MB (valeurs non additives entre images partageant des couches). Image locale non publiée, aucun run. PREP-01e EXECUTED_PASS avec avertissement InvalidDefaultArgInFrom (ARG BASE_IMAGE sans défaut valide, ligne 2). L'argument fourni a permis le build ; statut non-root observé dans la configuration, pas dans un processus exécuté. Aucun CS complet validé.
[DECISION] Corriger les trois Dockerfiles en fixant le RepoDigest observé comme valeur par défaut de BASE_IMAGE, sans changement du code applicatif ; revalidation nécessaire, ne pas présenter l'avertissement comme erreur de build. [PROPOSAL] PREP-01f : synchroniser le checkout propre via `git -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" pull --ff-only` (fast-forward seulement), puis vérifier HEAD, git status --short, et première ligne des trois Dockerfiles. Si divergence ou erreur, arrêter. Prochaine étape après preuve : rebuild contrôlé avec conservation de l'ancien ID sous tag de sauvegarde local, sans --build-arg, vérification absence avertissement et inspect ; aucun tag publié écrasé. Aucun run avant validation.

## PREP-01f — synchronisation du correctif (24/11/2026)
[OBSERVED] ENV-01 : `git pull --ff-only` via clé dédiée, fast-forward 5597a3c..1d50e72, 7 fichiers modifiés, HEAD `1d50e727042d163f565ae48fb4b638d0ddfdc0ab`, `git status --short` vide, première ligne des trois Dockerfiles = `ARG BASE_IMAGE=python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df`. PREP-01f EXECUTED_PASS ; durée non mesurée, aucun rebuild/run observé. [PROPOSAL] PREP-01g : depuis labs/cloudshop, `docker tag cloudshop-monolith:1.0 cloudshop-monolith:pre-fix` (tag local de sauvegarde), `time docker build -f Dockerfile.monolith -t cloudshop-monolith:1.0 .`, puis `docker image inspect cloudshop-monolith:1.0 --format 'ID={{.Id}} Architecture={{.Architecture}} Size={{.Size}} User={{.Config.User}}'` et `docker image ls --filter reference='cloudshop-monolith:*'`. Attendu : succès sans InvalidDefaultArgInFrom, utilisateur non-root conservé. Aucun push. Retour arrière : retagger pre-fix en 1.0 si nécessaire, après contrôle. Attendre sorties avant run ; aucun CS complet validé.

## PREP-01g — image reconstruite, preuve partielle (24/11/2026)
[OBSERVED] Sorties inspect et image ls : cloudshop-monolith:1.0 ID sha256:60d4bfb40756c98ace4f34d19be9585e5229f98159d79560b7e943722d5671fd, amd64, Size=185328518 octets, User=10001:10001 ; pre-fix ID c53d1e75f285 (image initiale conservée). Les deux affichent 185 MB disk usage et 45.3 MB content size ; ne pas additionner les couches partagées. Le changement d'ID et la sauvegarde sont constatés. Sortie du build et temps non fournis : disparition de l'avertissement non confirmée, PREP-01g REVALIDATION_REQUIRED pour ces critères lors d'un replay ; pas de rebuild immédiat nécessaire. Aucun run encore observé.
[PROPOSAL] CS-01a : première exécution locale et tests HTTP, sans prétendre valider le pull de l'image applicative depuis un registre ni le navigateur. Précontrôle nom/port ; si libres :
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
Attendu : conteneur Up, /health 200, 3 produits, commande P01 x 2 total_cents=5000 et HTTP 200. Écriture : conteneur local, port loopback uniquement ; retour arrière docker stop cloudshop-monolith (suppression seulement après accord). En cas d'erreur de démarrage, fournir logs et ps, ne pas supprimer ni relancer à l'aveugle. CS-01 reste PREPARED jusqu'aux preuves complètes.

## CS-01a — premier run local et API (24/11/2026)
[OBSERVED] ENV-01 : précontrôle docker ps -a vide et ss sans listener sur 18080. `time docker run -d --name cloudshop-monolith --label training.cloudshop=true -p 127.0.0.1:18080:8080 cloudshop-monolith:1.0` retourne ID 508fba4b67365552f85e256094867cd6053b7ca594da28e92639240cf3025859, real 1.177 s, user/sys 0.012 s chacun (durée de commande, pas temps exact de disponibilité). Image précédemment inspectée 60d4bfb40756. Trois curls : GET /health HTTP 200 {status:ok,component:monolithe} ; GET /api/products HTTP 200 P01 Clavier 2500, P02 Souris 1500, P03 Casque 4000 centimes ; POST /api/orders P01 quantité 2 HTTP 200, total_cents=5000, order_version=1.0, order_instance=508fba4b6736, message « Commande simulée acceptée ». CS-01a EXECUTED_PASS pour exécution et API nominales ; CS-01 global PREPARED (UI et distribution à valider). Aucun ps/logs après run, aucune mesure RAM/CPU ni capture navigateur fournis. Conteneur laissé en fonctionnement selon dernières réponses ; aucune persistance revendiquée.
[PROPOSAL] CS-01b : relever ps/logs, stats instantanées (pas pic) et GET / sur VM :
```bash
docker ps --filter name=cloudshop-monolith
docker logs --tail 10 cloudshop-monolith
docker stats --no-stream --format '{{.Name}} {{.CPUPerc}} {{.MemUsage}}' cloudshop-monolith
curl --fail --max-time 5 -sS -o /dev/null -w 'HTTP %{http_code}\n' http://127.0.0.1:18080/
```
Puis depuis le poste client, tunnel SSH via chemin d'accès déjà autorisé : `ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:28080:127.0.0.1:18080 ben@<hote-SSH-ENV01>` (remplacer hôte, conserver options/port/jump habituels), laisser ouvert, navigateur http://127.0.0.1:28080 ; choisir Clavier, quantité 2, Commander. Capture expurgée du résultat, sans données privées. Port 28080 local choisi pour éviter collision avec 18080 sur poste client ; aucun changement firewall ni publication externe. Ctrl+C ferme le tunnel. CS-10 partiel seulement (accès monolithe), aucun test de stop/start avant preuve. Si accès SSH direct indisponible, préciser chemin autorisé sans secret ; pas d'ouverture publique.

### CS-01b — première tentative de tunnel (24/11/2026)
[OBSERVED] Commande lancée depuis ENV-01 elle-même au lieu du poste navigateur, avec port SSH par défaut 22 ; réponse `Connection refused`. [SOURCE utilisateur] Port SSH habituel 2282. [PROPOSAL] Refaire depuis PowerShell sur le poste client, via chemin SSH autorisé, avec `ssh -p 2282 -N -o ExitOnForwardFailure=yes -L 127.0.0.1:28080:127.0.0.1:18080 ben@<hote-SSH-ENV01>` ; adresse interne non archivée. Garder le terminal ouvert et tester http://127.0.0.1:28080. Si le poste ne joint pas l'adresse privée, utiliser le chemin SSH habituel (VPN/jump si nécessaire), sans modifier le pare-feu. Aucun résultat navigateur ni mesures stats reçus ; CS-01b reste PREPARED. Aucun arrêt de conteneur demandé.

### CS-01b — tunnel SSH confirmé par HTTP (24/11/2026)
[OBSERVED] Poste Windows, PowerShell, tunnel SSH port 2282, port client 28080 vers loopback VM 18080. `Test-NetConnection -ComputerName 127.0.0.1 -Port 28080` : TcpTestSucceeded=True, interface Loopback Pseudo-Interface 1. `curl.exe -v --max-time 5 http://127.0.0.1:28080/health` : connexion établie, HTTP/1.0 200 OK, Server: CloudShop Python/3.12.16, Date: Tue, 24 Nov 2026 07:57:47 GMT, JSON {"status":"ok","component":"monolithe"}. Accès HTTP distant au monolithe via tunnel validé ; aucune modification pare-feu demandée. CS-10 partiel (transport HTTP monolithe), CS-01b reste PREPARED pour UI réelle et mesures. [OPEN] Navigateur Windows http://127.0.0.1:28080, sélectionner Clavier quantité 2, Commander ; capture expurgée. Fournir également ps/logs/stats/GET / sur ENV-01 selon protocole. Ne pas confondre succès de /health et preuve du rendu/commande navigateur. Garder tunnel ouvert pendant essai, Ctrl+C pour le fermer. Aucun CS complet validé.

### CS-01b — anomalie de routage avec query string (24/11/2026)
[OBSERVED] Capture navigateur Windows : adresse `127.0.0.1:28080/?utm_source=chatgpt.com`, réponse JSON {"error":"Route inconnue"}. Le serveur applicatif répond via le tunnel ; statut HTTP non affiché sur capture (404 attendu selon code, à confirmer). Le formateur indique deux tunnels WireGuard simultanés pour accès Proxmox ; aucun défaut réseau démontré sur ce trajet. Ne pas modifier VPN/pare-feu. [DIAGNOSIS] Code de la révision testée compare self.path/h.path (inclut query string) à "/" et autres routes exactes. [DECISION] Corriger centralement avec route_path = self.path.partition("?")[0], utiliser ce champ dans health/info/catalogue/commandes et logs ; aucune modification du contrat métier, des ports ni de la version pédagogique 1.0. Correctif rédigé et relu, non exécuté. CS-01b tentative UI EXECUTED_FAIL (query string), CS-01 global PREPARED. [NEXT] Tester manuellement URL nue http://127.0.0.1:28080/ saisie dans barre d'adresse, Clavier x2, Commander ; relever capture expurgée et ps/logs/stats/GET / sur VM. Puis synchroniser le correctif, construire une image candidate locale distincte avant remplacement contrôlé du conteneur, conserver image/conteneur antérieurs pour rollback. Tester / et /?utm_source=chatgpt.com (200 HTML), /health?probe=1 et /api/products?probe=1 (200), POST /api/orders?probe=1 (5000 centimes HTTP 200) et /inconnue?probe=1 (404), puis UI réelle. Régression routes distribuées à CS-03. Aucun PASS du correctif sans preuve ENV-01.

### CS-01b — URL nue affichée (24/11/2026)
[OBSERVED — déclaration utilisateur] Après saisie de l'URL nue, la page boutique est visible dans le navigateur Windows. Le formateur a sélectionné Clavier, quantité 2, puis cliqué sur Commander. Le contenu de la réponse de commande n'a pas encore été communiqué ; capture et mesures non reçues. Le contournement de la query string fonctionne pour l'affichage ; correctif Git non encore déployé. [NEXT] Fournir capture expurgée du résultat (attendu : confirmation simulée 50,00 EUR, version 1.0), puis sur ENV-01 : `docker ps --filter name=cloudshop-monolith`, `docker stats --no-stream cloudshop-monolith`, `docker logs --tail 15 cloudshop-monolith`, `curl -sS -o /dev/null -w 'HTTP %{http_code}\n' http://127.0.0.1:18080/`. Garder conteneur et tunnel actifs. CS-01b non clôturé, CS-10 transport et affichage monolithe partiellement vérifiés, aucun CS complet validé. Ensuite synchronisation et régression correctif selon protocole.

### CS-01b — confirmation navigateur et mesures (24/11/2026)
[OBSERVED] Capture fournie dans le chat (image(1).png, binaire non archivé dans Git) : CloudShop, trois produits Clavier 25 EUR, Souris 15 EUR, Casque 40 EUR, Clavier sélectionné, quantité 2, « Commande simulée acceptée — 50,00 € », architecture monolithe, Catalogue et dernière réponse Commandes 1.0 / 508fba4b6736, aucun paiement ni commande enregistrée. UI nominale via tunnel Windows validée. [OBSERVED] docker ps : conteneur 508fba4b6736 Up 18 min, image cloudshop-monolith:1.0, python catalogue.py, publication 127.0.0.1:18080->8080/tcp. docker stats --no-stream : CPU 0.01 %, RAM 15.66 MiB / 7.755 GiB (0.20 %), NET I/O 13.1 kB / 17.3 kB, BLOCK I/O 0 B / 0 B, PIDS 1. Échantillon ponctuel sans charge contrôlée, non pic ni dimensionnement. docker logs : démarrage monolithe 1.0, GET /health 200 0.14 ms, /info 200 0.11 ms, /api/products 200 0.20 ms, POST /api/orders 200 0.18 ms, GET / 200 0.24 ms ; anciennes réponses GET / 404 (0.10/0.14/0.13 ms, logs sans query) et favicon.ico 404 0.14 ms ; ne pas attribuer individuellement les 404 à une query sans preuve. Dernier curl / HTTP 200. Durées internes applicatives, non latence réseau. CS-01b EXECUTED_PASS sur URL nue, échec query conservé ; CS-01 global PREPARED (distribution et régression), CS-10 monolithe vérifié, variante services à tester. Capture à archiver séparément ultérieurement, aucune prétention de fichier image Git. 
[PROPOSAL] CS-01c : synchroniser correctif d8aa4d23e70854e4828c82b820b9b15ed24585ce (fast-forward, arbre propre), puis construire candidat local distinct sans toucher au conteneur actif. Commandes :
```bash
cd ~/ambient-it-kubernetes-training
git status --short
# Si arbre propre uniquement :
git -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" pull --ff-only
git rev-parse HEAD
git status --short
git merge-base --is-ancestor d8aa4d23e70854e4828c82b820b9b15ed24585ce HEAD && echo ROUTE_FIX_PRESENT
```
Uniquement après succès et ROUTE_FIX_PRESENT :
```bash
cd ~/ambient-it-kubernetes-training/labs/cloudshop
if docker image inspect cloudshop-monolith:1.0-routefix >/dev/null 2>&1; then
  echo 'Candidate tag already exists; stop'
else
  time docker build --progress=plain -f Dockerfile.monolith -t cloudshop-monolith:1.0-routefix . && docker image inspect cloudshop-monolith:1.0-routefix --format 'ID={{.Id}} Architecture={{.Architecture}} Size={{.Size}} User={{.Config.User}}'
fi
```
Attendre sortie build complète (temps, avertissements, ID) avant démarrage de candidat ; aucun tag existant écrasé, aucun stop/push. Si échec, conserver monolithe actuel ; rollback non nécessaire pour le service actif. Prévoir test candidat sur port loopback libre distinct, puis remplacement contrôlé après régression.

### CS-01c — build candidat correctif (24/11/2026)
[OBSERVED] ENV-01 : ROUTE_FIX_PRESENT affiché (correctif d8aa4d23e70854e4828c82b820b9b15ed24585ce ancêtre de HEAD ; SHA HEAD exact non fourni). Build `docker build --progress=plain -f Dockerfile.monolith -t cloudshop-monolith:1.0-routefix .` réussi, real 11.208 s, user 0.125 s, sys 0.053 s, WORKDIR CACHED ; aucun avertissement dans sortie fournie, y compris InvalidDefaultArgInFrom. ID sha256:7d02baff8247b8712e083210a929cdf4d19acfdf4cf130caea61b48fefbb18a3, amd64, Size=185328580 octets, User=10001:10001. CS-01c EXECUTED_PASS (build uniquement) ; ancien conteneur non arrêté par ces commandes. Correction du défaut BASE_IMAGE confirmée pour le build monolithe sur cette révision, temps du rebuild PREP-01g historique toujours inconnu. Aucun test HTTP candidat exécuté. [NEXT] CS-01d : précontrôler nom cloudshop-monolith-routefix et port loopback 18082 ; lancer candidat sur 127.0.0.1:18082:8080, tester les routes normales et avec query string selon protocole, garder ancien monolithe 18080 intact. Puis décider remplacement et CS-02. [DECISION pédagogique rappelée] Développement/correctifs/accès Git/mesures et validation technique relèvent de PREP hors classe ; CLASS ne retient que manipulations Docker/Kubernetes pertinentes à partir d'artefacts préparés, pas la programmation Python ni le débogage de ce défaut.
