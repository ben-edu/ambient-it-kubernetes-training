# LAB-01 — registres et consolidation
[DRAFT] VM de formation isolée uniquement. Monolithe, Catalogue et Commandes 1.1 actifs après J1-AM-05. Registre local préparé par le formateur ; ne pas installer ni modifier TLS. Ne pas poursuivre après erreur sans contrôle. Les références lab01/* sont réservées à ce TP, vérifier leur disponibilité avec le formateur. 

## A — accès (11:49–11:56)
```bash
curl --noproxy '*' --cacert "$HOME/.cloudshop-registry/ca.crt" --max-time 5 -sS -w '\nHTTP %{http_code}\n' https://127.0.0.1:15000/v2/
curl --noproxy '*' --cacert "$HOME/.cloudshop-registry/ca.crt" --max-time 10 -sS --user cloudshop -w '\nHTTP %{http_code}\n' https://127.0.0.1:15000/v2/
```
Saisir le mot de passe au second prompt, hors partage écran. --noproxy '*' évite un proxy pour ce service local ; --max-time borne la requête. Noter les statuts. --cacert vérifie la confiance TLS ; --user fournit le compte, pas le mot de passe en argument. 401 est une réponse attendue, pas une panne du registre. Ne pas utiliser -k.
Ouvrir un shell Bash dédié au TP :
```bash
bash --noprofile --norc
umask 077
DOCKER_CONFIG="$(mktemp -d "$HOME/.cloudshop-client.XXXXXX")" && export DOCKER_CONFIG
```
STOP si la création du dossier échoue ; ne jamais utiliser une configuration Docker héritée. Vérifier ce nouveau chemin avec le formateur, sans afficher son contenu. Ensuite seulement :
```bash
trap 'docker logout 127.0.0.1:15000 >/dev/null 2>&1 || true' EXIT
docker login 127.0.0.1:15000 --username cloudshop
```
Le shell sans fichiers de démarrage et le dossier neuf limitent le risque de réutiliser une config héritée ; vérifier le helper Docker réellement utilisé en PREP (pas garanti par DOCKER_CONFIG seul). Le client peut stocker les credentials sous forme réversible ; ne pas afficher config.json. Si échec, prévenir le formateur et fermer la session après logout.

## B — tag, push, pull (11:56–12:08)
```bash
docker image inspect cloudshop-monolith:1.0 --format '{{.Id}}'
docker image ls
bash "$HOME/cloudshop-lab/labs/day-01/morning/registry.sh" target-monolith && \
docker tag cloudshop-monolith:1.0 127.0.0.1:15000/lab01/cloudshop-monolith:1.0 && \
docker push 127.0.0.1:15000/lab01/cloudshop-monolith:1.0 && \
docker pull 127.0.0.1:15000/lab01/cloudshop-monolith:1.0
docker image inspect cloudshop-monolith:1.0 127.0.0.1:15000/lab01/cloudshop-monolith:1.0 --format 'ID={{.Id}} Tags={{.RepoTags}} Digests={{.RepoDigests}}'
```
Le garde target-monolith doit afficher REGISTRY_TARGET_FREE avant tag/push ; il exige absence du tag local et réponse authentifiée 404 NAME_UNKNOWN/MANIFEST_UNKNOWN du registre. Saisir le mot de passe au prompt, hors partage écran. Si erreur, STOP ; une liste locale ne prouve pas l'absence distante. Si collision, ne pas écraser. Tag ajoute une référence, push publie, pull récupère la référence distante et les couches nécessaires. Relever digest complet dans push et pull, comparer ID local. Aucun retrait de tag nécessaire ; cache possible, pas un pull froid. 

## C — couches et espace (12:08–12:17)
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/registry.sh" target-commandes && \
docker tag cloudshop-commandes:class-1.1 127.0.0.1:15000/lab01/cloudshop-commandes:class-1.1 && \
docker push 127.0.0.1:15000/lab01/cloudshop-commandes:class-1.1
docker image ls
docker image inspect cloudshop-monolith:1.0 cloudshop-commandes:class-1.1 --format '{{.RepoTags}} {{json .RootFS.Layers}}'
docker system df
docker logout 127.0.0.1:15000
```
STOP si logout échoue ; ne pas enlever le trap. Après logout réussi et contrôle privé du client (aucun credential restant, aucun helper non maîtrisé, selon PREP), seulement alors :
```bash
trap - EXIT
exit
```
Même garde pour Commandes avant tag/push ; ne pas poursuivre si erreur. Exécuter un groupe de commandes à la fois, vérifier le code de retour avant le groupe suivant. Relever couches communes, messages Pushed / Mounted / Already exists si présents. Les identifiants RootFS sont des digests de couches non compressées, pas nécessairement les digests affichés par push. docker system df mesure le moteur local entier, pas uniquement le registre. Ne pas additionner les tailles des tags pour calculer l'espace unique. Logout retire l'auth de ce client ; si erreur logout ne pas enlever le trap ni quitter sans contrôle. Vérifier le client dédié selon PREP ; aucun config.json affiché.

## D — défi autonome (12:17–12:27)
Sans recopier la correction, retrouver les conteneurs actifs et les images qu'ils utilisent, vérifier l'identité et la configuration de Catalogue, puis prouver qu'une commande P01 quantité 2 réussit dans les microservices. Relever une ligne de log et expliquer pourquoi Commandes n'a pas de port hôte publié. Identifier le tag qui vient d'être publié et son digest relevé à B/C. Ne modifier aucune ressource. 
Livrable : commandes utilisées, 4 observations et une phrase expliquant le rôle du registre. 

## E — correction active (12:27–12:30)
Chaque stagiaire donne une observation. Question de transfert : si plusieurs machines doivent maintenir un nombre d'instances et remplacer automatiquement un processus qui disparaît, que manque-t-il aux commandes manuelles ? Laisser les trois conteneurs actifs, registre si réussi et sauvegardes arrêtées ; ne pas effacer tags/volumes. Contrôler les quatre références golden :
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" retained
```
Fermer les tunnels et le shell DOCKER_CONFIG dédié. Si garde échoue, STOP avant cluster. 

Fiche des options et commandes : [COMMANDS_AM_FR](../COMMANDS_AM_FR.md). Les contrôles de garde C02 restent obligatoires ; la fiche ne remplace pas l'ordre du TP.
