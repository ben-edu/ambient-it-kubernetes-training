# LAB-01 — Lancer et observer CloudShop
[DRAFT] Durée prévue 36 min, à partir de 10:09. Travail sur votre VM de formation uniquement, dans le terminal Linux, sauf tunnel indiqué. Ne pas exécuter sur une machine de production. Le code est fourni. Ne pas installer Docker ni modifier le pare-feu. En cas de blocage, montrer l'erreur au formateur (sans identifiant secret).
 
## A — Récupérer une image (10:09–10:12)
[Illustration S18](../../assets/j1-am-04/S18.svg). Avant d'exécuter : le téléchargement lance-t-il un programme ?
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" start && docker pull python:3.12-slim-bookworm
docker image ls python
docker image inspect cloudshop-monolith:1.0 --format '{{.Id}} {{.Architecture}}'
```
STOP si le garde start échoue, avant tout pull/run. Il vérifie la VM, les quatre références golden et l'absence de collision de départ ; le registre PREP peut être actif. Relevez les références et l'identifiant de l'image CloudShop préparée. Le tag Python peut évoluer ; le prototype est construit depuis une base épinglée. Si réseau indisponible, le formateur utilise la base préchargée, sans prétendre avoir effectué un pull. Si CloudShop manque, ne pas improviser un build : demander le pack préparé.
 
## B — Démarrer le monolithe (10:12–10:16)
Vérifiez que le nom et le port sont libres (sorties attendues : pas de conteneur homonyme, pas de listener) :
```bash
docker ps -a
ss -lntH 'sport = :18080'
```
Si collision, ne pas poursuivre. Sinon :
```bash
docker run -d --pull=never --name cloudshop-monolith \
  --label training.cloudshop=true \
  -p 127.0.0.1:18080:8080 cloudshop-monolith:1.0

docker ps
```
Notez l'ID, le port hôte et le port interne. -d : arrière-plan ; --pull=never : image locale obligatoire ; --name : nom stable ; --label : repérage du lab ; -p : association port hôte loopback/port conteneur. Pourquoi le port hôte est-il différent du port du programme ?
 
## C — Vérifier la fonction métier (10:16–10:23)
[Illustration S19](../../assets/j1-am-04/S19.svg).
```bash
curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/health
curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/api/products
curl --noproxy '*' -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' \
  -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/api/orders
```
Calculez vous-même le total, comparez la réponse. Relevez le statut HTTP et l'instance. --noproxy '*' : aucun proxy pour les requêtes locales ; --max-time 5 : délai total maximum en secondes ; -sS : sortie sans progression mais erreurs visibles ; -w : statut en fin de sortie ; -H : type JSON ; -d : corps et POST implicite.
Dans le navigateur Ubuntu de votre VM DaaS, ouvrir http://127.0.0.1:18080/ (même VM, aucun tunnel nécessaire). Sélectionner Clavier, quantité 2, Commander. Seulement si un accès navigateur distant par SSH a été validé par le formateur, ouvrir un second terminal sur votre poste, substituer les valeurs fournies par le formateur (ne pas copier les chevrons) :
```bash
ssh -p <PORT_SSH> -N -o ExitOnForwardFailure=yes -L 127.0.0.1:28080:127.0.0.1:18080 <UTILISATEUR>@<HOTE>
```
Conserver la session ouverte et saisir http://127.0.0.1:28080/ dans le navigateur ; sélectionner Clavier, quantité 2, Commander. Si tunnel bloqué, continuer avec curl et démonstration formateur ; ne pas exposer le port publiquement. -p fixe le port SSH ; -N ne lance pas de commande distante ; -o ExitOnForwardFailure=yes arrête la tentative si le forward ne peut être créé ; -L lie le port local au loopback de la VM. Fermer le tunnel optionnel après vérification.
 
## D — Observer l'environnement (10:23–10:35)
[Illustration S20](../../assets/j1-am-04/S20.svg).
```bash
docker ps
docker logs --tail 10 cloudshop-monolith
docker exec cloudshop-monolith id
docker exec cloudshop-monolith cat /app/VERSION
docker inspect cloudshop-monolith
```
Relevez une ligne de log correspondant à votre commande, l'utilisateur et la version. Dans la sortie JSON de inspect, Id est l'ID du conteneur, Image est l'ID de son image, State.Status l'état, Config.User l'utilisateur configuré. Si la sortie est trop longue, le formateur fournit le format ciblé de la fiche de référence. Puis explorer sans modifier :
```bash
docker exec -it cloudshop-monolith sh
pwd
ls -l /app
exit
docker ps
```
-it : entrée interactive + pseudo-terminal ; sh : shell supplémentaire, exit ferme ce shell, pas le serveur principal. Répondez : image et conteneur ont-ils le même ID ? Pourquoi exit n'a-t-il pas arrêté la boutique ?
 
## E — Arrêter et rétablir (10:35–10:45)
[Illustration S21](../../assets/j1-am-04/S21.svg). Prédire avant arrêt : page, catalogue, commandes ?
```bash
docker inspect -f '{{.Id}} {{.State.Status}}' cloudshop-monolith
docker stop cloudshop-monolith
docker ps -a --filter 'name=^/cloudshop-monolith$'
docker inspect -f 'Exit={{.State.ExitCode}} OOM={{.State.OOMKilled}}' cloudshop-monolith
curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/health
```
Les deux commandes inspect ciblées servent à comparer exactement l'ID et le statut, et le code de sortie / OOMKilled. -f sélectionne les champs JSON. La dernière requête doit échouer si seule instance et port libre ; noter l'erreur, ne pas la traiter comme erreur du TP. 
```bash
docker start cloudshop-monolith
docker inspect -f '{{.Id}} {{.State.Status}}' cloudshop-monolith
curl --noproxy '*' -sS --max-time 5 -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/health
curl --noproxy '*' -sS --max-time 5 -H 'Content-Type: application/json' \
  -d '{"product_id":"P01","quantity":2}' \
  -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/api/orders
```
Si première requête trop rapide, attendre deux secondes et réessayer une fois ; si échec persistant, lire ps/logs et appeler le formateur. Comparez ID avant/après et réponse métier. Laissez monolithe démarré pour la suite. Pas de rm/prune. 
### À remettre (dans les notes de TP)
Référence image, ID avant/après, ports, total, log de commande, UID/GID, statut avant/pendant/après, interprétation en deux phrases. Bonus si avance : docker stats --no-stream cloudshop-monolith (un instantané, pas un maximum). 

[C04a] Progression : une commande à la fois, puis observation. La garde et les formats d'inspection nécessaires restent dans la fiche, pas de longue commande projetée. `docker ps -a` montre aussi le registre PREP, qui n'est pas le monolithe. Les identifiants réels sont à relever ; aucune sortie ne doit être inventée.

Fiche des options et commandes : [COMMANDS_AM_FR](../COMMANDS_AM_FR.md). Les contrôles de garde C02 restent obligatoires ; la fiche ne remplace pas l'ordre du TP.
