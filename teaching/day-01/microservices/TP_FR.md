# LAB-01 suite — Construire et exploiter les microservices
[DRAFT] VM stagiaire dédiée seulement ; monolithe actif. Exécuter une étape à la fois. En cas d'erreur arrêter, demander au formateur. Aucun secret, aucun port public. Les commandes suivantes ne sont pas à lancer sur ENV-01 actuel.
## A — construire (10:51–11:02)
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" build-v1 && \
cd "$HOME/cloudshop-lab/labs/cloudshop" && \
cat Dockerfile.catalogue Dockerfile.commandes && \
docker build --platform linux/amd64 -f Dockerfile.catalogue -t cloudshop-catalogue:class-1.0 . && \
docker build --platform linux/amd64 -f Dockerfile.commandes -t cloudshop-commandes:class-1.0 .
docker image ls
```
STOP si le garde échoue ; ne lancer aucune commande suivante. Les tags class-* sont distincts des quatre références golden ; les versions applicatives restent 1.0/1.1. Exécuter chaque étape séparément, pas de collage du TP entier. Si build échoue, seul le formateur peut autoriser le fallback documenté dans PREP, noté NON BUILD. Ne jamais écraser une référence golden. -f fichier, -t nom:tag, . contexte. Repérer FROM, WORKDIR, COPY, ARG/RUN, ENV, USER, EXPOSE et CMD ; quel code n'est pas copié dans Catalogue ? 
## B — réseau et lancement (11:02–11:12)
```bash
docker ps -a
docker network ls
ss -lntH 'sport = :18081'
```
Si noms de conteneurs/sauvegardes ou réseau cloudshop-lab existent ou port occupé : arrêter. Observer toutes les ressources, y compris le registre PREP et tout conteneur non lab. Sinon :
```bash
docker network create --driver bridge --label training.cloudshop=true cloudshop-lab
docker run -d --pull=never --name cloudshop-commandes \
  --network cloudshop-lab --network-alias commandes \
  --label training.cloudshop=true cloudshop-commandes:class-1.0
docker run -d --pull=never --name cloudshop-catalogue \
  --network cloudshop-lab --label training.cloudshop=true \
  -p 127.0.0.1:18081:8080 cloudshop-catalogue:class-1.0
docker ps
docker network inspect cloudshop-lab
```
Chercher la section Containers, les deux noms et IPv4Address ; les deux endpoints attendus concernent cette étape. --driver bridge : type de réseau local ; --network rattache au bridge ; --network-alias définit le nom DNS ; seul Catalogue publie un port. Les IP peuvent varier.
## C — comparer (11:12–11:20)
```bash
docker exec cloudshop-catalogue python -c 'import socket; print(socket.gethostbyname("commandes"))'
docker exec cloudshop-catalogue python -c 'import urllib.request; print(urllib.request.urlopen("http://commandes:8080/health",timeout=3).read().decode())'
for port in 18080 18081; do
  curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' "http://127.0.0.1:$port/info"
  curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' "http://127.0.0.1:$port/api/products"
  curl --noproxy '*' -sS --max-time 5 -H 'Content-Type: application/json' \
    -d '{"product_id":"P01","quantity":2}' \
    -w '\nHTTP %{http_code}\n' "http://127.0.0.1:$port/api/orders"
done
```
Comparer versions, instances, trois produits et total. Python ici est un outil de diagnostic déjà présent, pas un exercice de programmation. Dans le navigateur Ubuntu de la même VM DaaS, ouvrir http://127.0.0.1:18081/ et comparer avec 18080. Tunnel client 28081 vers VM 18081 uniquement si SSH validé (mêmes options que LAB-01) ; sinon curl.
## D — configuration (11:20–11:28)
Vérifier `docker ps -a` et noter les IDs ; cloudshop-catalogue-before-config doit être absent. Ne poursuivre que si conteneurs de TP et état attendu.
```bash
docker inspect -f '{{.Name}} {{.Id}} {{.Image}}' cloudshop-catalogue cloudshop-commandes
docker stop cloudshop-catalogue
docker rename cloudshop-catalogue cloudshop-catalogue-before-config
docker run -d --pull=never --name cloudshop-catalogue \
  --network cloudshop-lab --label training.cloudshop=true \
  -p 127.0.0.1:18081:8080 -e SHOP_MESSAGE='Formation Kubernetes' cloudshop-catalogue:class-1.0
docker inspect -f '{{.Name}} {{.Id}} {{.Image}} {{.State.Status}}' cloudshop-catalogue cloudshop-catalogue-before-config cloudshop-commandes
curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/info
```
-e fournit la variable au démarrage. Comparer ID conteneur, ID image et message ; Commandes n'a pas changé. Refaire commande C sur 18081 si doute.
## E — version ciblée (11:28–11:38)
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" build-v11 && \
cd "$HOME/cloudshop-lab/labs/cloudshop" && \
docker build --platform linux/amd64 -f Dockerfile.commandes --build-arg APP_VERSION=1.1 -t cloudshop-commandes:class-1.1 .
docker image ls cloudshop-commandes
docker inspect -f '{{.Name}} {{.Id}} {{.Image}}' cloudshop-catalogue cloudshop-commandes
```
Vérifier avec `docker ps -a` absence du nom cloudshop-commandes-before-upgrade avant remplacement ; le garde build-v11 a contrôlé l'absence du tag cible AVANT build. Seulement sur ressources TP :
```bash
docker stop cloudshop-commandes
docker rename cloudshop-commandes cloudshop-commandes-before-upgrade
docker run -d --pull=never --name cloudshop-commandes \
  --network cloudshop-lab --network-alias commandes \
  --label training.cloudshop=true cloudshop-commandes:class-1.1
docker inspect -f '{{.Name}} {{.Id}} {{.Image}} {{.State.Status}}' cloudshop-catalogue cloudshop-commandes
curl --noproxy '*' -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/orders
```
--build-arg intervient au build, contrairement à -e au run. Même contrat, message version 1.1. Comparer IDs. Pas de promesse zéro interruption.
## F — panne contrôlée (11:38–11:45)
Prédire les trois statuts avant l'arrêt. Ne stopper que Commandes du TP.
```bash
docker stop cloudshop-commandes
curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/health
curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/products
curl --noproxy '*' -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/orders
docker start cloudshop-commandes
curl --noproxy '*' -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/orders
docker ps
```
Si démarrage trop récent, attendre 2 secondes et réessayer une fois. Ne pas utiliser curl -f pour la panne attendue. Noter statuts, instances et message, expliquer dépendance. Laisser les trois conteneurs actifs, sauvegardes arrêtées, images disponibles pour registres. Aucun rm/prune. Vérifier les références golden avant la transition :
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" retained
```
Ce contrôle vérifie les quatre références golden (et base/registry) et le contexte, pas la fonction métier. Les options -f, --platform, -t, --build-arg, --network, --network-alias, -p, -e, --pull=never et les formats d'inspection sont détaillés dans la fiche de référence ; ne pas recopier une mutation après erreur. `&&` exécute la commande suivante seulement si la précédente réussit ; une barre oblique inverse en fin de ligne prolonge la commande.

Fiche des options et commandes : [COMMANDS_AM_FR](../COMMANDS_AM_FR.md). Les contrôles de garde C02 restent obligatoires ; la fiche ne remplace pas l'ordre du TP.
