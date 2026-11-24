# LAB-01 suite — Construire et exploiter les microservices
[DRAFT] VM stagiaire dédiée seulement ; monolithe actif. Exécuter une étape à la fois. En cas d'erreur arrêter, demander au formateur. Aucun secret, aucun port public. Les commandes suivantes ne sont pas à lancer sur ENV-01 actuel.
## A — construire (10:51–11:02)
```bash
cd ~/cloudshop
cat Dockerfile.catalogue Dockerfile.commandes
docker image ls cloudshop-catalogue
docker image ls cloudshop-commandes
docker build -f Dockerfile.catalogue -t cloudshop-catalogue:1.0 .
docker build -f Dockerfile.commandes -t cloudshop-commandes:1.0 .
docker image ls --filter 'reference=cloudshop-*'
```
Si un tag existe, faire contrôler avant build (ne pas écraser un artefact publié). -f fichier, -t nom:tag, . contexte. Repérer FROM, WORKDIR, COPY, ARG/RUN, ENV, USER, EXPOSE et CMD ; quel code n'est pas copié dans Catalogue ? 
## B — réseau et lancement (11:02–11:12)
```bash
docker ps -a --filter label=training.cloudshop=true
docker network ls
ss -lntH 'sport = :18081'
```
Si noms de conteneurs/sauvegardes ou réseau cloudshop-lab existent ou port occupé : arrêter. Vérifier aussi docker ps -a (même ressources non lab). Sinon :
```bash
docker network create --driver bridge --label training.cloudshop=true cloudshop-lab
docker run -d --pull=never --name cloudshop-commandes \
  --network cloudshop-lab --network-alias commandes \
  --label training.cloudshop=true cloudshop-commandes:1.0
docker run -d --pull=never --name cloudshop-catalogue \
  --network cloudshop-lab --label training.cloudshop=true \
  -p 127.0.0.1:18081:8080 cloudshop-catalogue:1.0
docker ps
docker network inspect cloudshop-lab --format '{{range .Containers}}{{println .Name .IPv4Address}}{{end}}'
```
Deux endpoints. --network rattache au bridge ; --network-alias définit le nom DNS ; seul Catalogue publie un port. Les IP peuvent varier.
## C — comparer (11:12–11:20)
```bash
docker exec cloudshop-catalogue python -c 'import socket; print(socket.gethostbyname("commandes"))'
docker exec cloudshop-catalogue python -c 'import urllib.request; print(urllib.request.urlopen("http://commandes:8080/health",timeout=3).read().decode())'
for port in 18080 18081; do
  curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' "http://127.0.0.1:$port/info"
  curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' "http://127.0.0.1:$port/api/products"
  curl -sS --max-time 5 -H 'Content-Type: application/json' \
    -d '{"product_id":"P01","quantity":2}' \
    -w '\nHTTP %{http_code}\n' "http://127.0.0.1:$port/api/orders"
done
```
Comparer versions, instances, trois produits et total. Python ici est un outil de diagnostic déjà présent, pas un exercice de programmation. Si accès navigateur préparé, ouvrir tunnel distinct client 28081 vers VM 18081 (mêmes options que LAB-01) ; sinon curl.
## D — configuration (11:20–11:28)
Noter les IDs et vérifier que cloudshop-catalogue-before-config est absent. Ne poursuivre que si conteneurs de TP et état attendu.
```bash
docker inspect -f '{{.Name}} {{.Id}} {{.Image}}' cloudshop-catalogue cloudshop-commandes
docker stop cloudshop-catalogue
docker rename cloudshop-catalogue cloudshop-catalogue-before-config
docker run -d --pull=never --name cloudshop-catalogue \
  --network cloudshop-lab --label training.cloudshop=true \
  -p 127.0.0.1:18081:8080 -e SHOP_MESSAGE='Formation Kubernetes' cloudshop-catalogue:1.0
docker inspect -f '{{.Name}} {{.Id}} {{.Image}} {{.State.Status}}' cloudshop-catalogue cloudshop-catalogue-before-config cloudshop-commandes
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/info
```
-e fournit la variable au démarrage. Comparer ID conteneur, ID image et message ; Commandes n'a pas changé. Refaire commande C sur 18081 si doute.
## E — version ciblée (11:28–11:38)
```bash
docker build -f Dockerfile.commandes --build-arg APP_VERSION=1.1 -t cloudshop-commandes:1.1 .
docker image ls cloudshop-commandes
docker inspect -f '{{.Name}} {{.Id}} {{.Image}}' cloudshop-catalogue cloudshop-commandes
```
Vérifier absence du nom cloudshop-commandes-before-upgrade et tag non conflictuel avant opérations. Seulement sur ressources TP :
```bash
docker stop cloudshop-commandes
docker rename cloudshop-commandes cloudshop-commandes-before-upgrade
docker run -d --pull=never --name cloudshop-commandes \
  --network cloudshop-lab --network-alias commandes \
  --label training.cloudshop=true cloudshop-commandes:1.1
docker inspect -f '{{.Name}} {{.Id}} {{.Image}} {{.State.Status}}' cloudshop-catalogue cloudshop-commandes
curl -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/orders
```
--build-arg intervient au build, contrairement à -e au run. Même contrat, message version 1.1. Comparer IDs. Pas de promesse zéro interruption.
## F — panne contrôlée (11:38–11:45)
Prédire les trois statuts avant l'arrêt. Ne stopper que Commandes du TP.
```bash
docker stop cloudshop-commandes
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/health
curl -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/products
curl -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/orders
docker start cloudshop-commandes
curl -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/orders
docker ps --filter label=training.cloudshop=true
```
Si démarrage trop récent, attendre 2 secondes et réessayer une fois. Ne pas utiliser curl -f pour la panne attendue. Noter statuts, instances et message, expliquer dépendance. Laisser les trois conteneurs actifs, sauvegardes arrêtées, images disponibles pour registres. Aucun rm/prune.
