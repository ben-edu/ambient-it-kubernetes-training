# LAB-01 — registres et consolidation
[DRAFT] VM de formation isolée uniquement. Monolithe, Catalogue et Commandes 1.1 actifs après J1-AM-05. Registre local préparé par le formateur ; ne pas installer ni modifier TLS. Ne pas poursuivre après erreur sans contrôle. Les références lab01/* sont réservées à ce TP, vérifier leur disponibilité avec le formateur. 

## A — accès (11:49–11:56)
```bash
curl --cacert "$HOME/.cloudshop-registry/ca.crt" --max-time 5 -sS -w '\nHTTP %{http_code}\n' https://127.0.0.1:15000/v2/
curl --cacert "$HOME/.cloudshop-registry/ca.crt" --max-time 10 -sS --user cloudshop -w '\nHTTP %{http_code}\n' https://127.0.0.1:15000/v2/
```
Saisir le mot de passe au second prompt. Noter les statuts. --cacert vérifie la confiance TLS ; --user fournit le compte, pas le mot de passe en argument. 401 est une réponse attendue, pas une panne du registre. Ne pas utiliser -k.
Ouvrir un shell Bash dédié au TP :
```bash
bash
umask 077
export DOCKER_CONFIG="$(mktemp -d "$HOME/.cloudshop-client.XXXXXX")"
docker login 127.0.0.1:15000 --username cloudshop
```
Le client peut stocker les credentials sous forme réversible ; ne pas afficher config.json. Si échec, prévenir le formateur et fermer la session après logout.

## B — tag, push, pull (11:56–12:08)
```bash
docker image inspect cloudshop-monolith:1.0 --format '{{.Id}}'
docker image ls --filter 'reference=127.0.0.1:15000/lab01/*'
docker tag cloudshop-monolith:1.0 127.0.0.1:15000/lab01/cloudshop-monolith:1.0
docker push 127.0.0.1:15000/lab01/cloudshop-monolith:1.0
docker pull 127.0.0.1:15000/lab01/cloudshop-monolith:1.0
docker image inspect cloudshop-monolith:1.0 127.0.0.1:15000/lab01/cloudshop-monolith:1.0 --format 'ID={{.Id}} Tags={{.RepoTags}} Digests={{.RepoDigests}}'
```
Avant tag/push, confirmer avec le formateur que la destination est réservée et vide (la liste locale ne prouve pas l'absence distante). Si collision, ne pas écraser. Tag ajoute une référence, push publie, pull récupère la référence distante et les couches nécessaires. Relever digest complet dans push et pull, comparer ID local. Aucun retrait de tag nécessaire ; cache possible, pas un pull froid. 

## C — couches et espace (12:08–12:17)
```bash
docker tag cloudshop-commandes:1.1 127.0.0.1:15000/lab01/cloudshop-commandes:1.1
docker push 127.0.0.1:15000/lab01/cloudshop-commandes:1.1
docker image ls --filter 'reference=127.0.0.1:15000/lab01/*'
docker image inspect cloudshop-monolith:1.0 cloudshop-commandes:1.1 --format '{{.RepoTags}} {{json .RootFS.Layers}}'
docker system df
docker logout 127.0.0.1:15000
exit
```
Confirmer destination neuve avant push. Relever couches communes, messages Pushed / Mounted / Already exists si présents. Les identifiants RootFS sont des digests de couches non compressées, pas nécessairement les digests affichés par push. docker system df mesure le moteur local entier, pas uniquement le registre. Ne pas additionner les tailles des tags pour calculer l'espace unique. Logout retire l'auth de ce client ; ne pas supprimer le dossier CLI sans contrôle.

## D — défi autonome (12:17–12:27)
Sans recopier la correction, retrouver les conteneurs actifs et les images qu'ils utilisent, vérifier l'identité et la configuration de Catalogue, puis prouver qu'une commande P01 quantité 2 réussit dans les microservices. Relever une ligne de log et expliquer pourquoi Commandes n'a pas de port hôte publié. Identifier le tag qui vient d'être publié et son digest relevé à B/C. Ne modifier aucune ressource. 
Livrable : commandes utilisées, 4 observations et une phrase expliquant le rôle du registre. 

## E — correction active (12:27–12:30)
Chaque stagiaire donne une observation. Question de transfert : si plusieurs machines doivent maintenir un nombre d'instances et remplacer automatiquement un processus qui disparaît, que manque-t-il aux commandes manuelles ? Laisser les trois conteneurs actifs ; ne pas arrêter registre ni effacer tags/volumes. 
