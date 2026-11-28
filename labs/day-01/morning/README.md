# J1-AM — PREP / CLASS DaaS
[PREPARED 28/11/2026] Ne jamais exécuter sur ENV01 ou production. Après snapshot fournisseur confirmé et autorisation, uniquement VM de formation individualisée. [Contrat C02](../../../teaching/consolidation/C02_DAAS_CONTRACT.md). Dépendances pack C03 ouvertes.
## PREP registre, hors 21h
Dans terminal privé, pas de partage écran pendant saisies. Vérifier outil et droits avant toute installation : 
```bash
cd "$HOME/cloudshop-lab/labs/day-01/morning"
command -v openssl
command -v htpasswd
command -v curl
command -v python3
command -v sudo
```
Si htpasswd manque, demander accord formateur et contrôler simulation apt ; installation ciblée uniquement si aucun retrait/upgrade imprévu :
```bash
apt-get -s install --no-install-recommends --no-upgrade apache2-utils
```
Après revue/autorisation explicites : sudo apt-get install --no-install-recommends --no-upgrade apache2-utils ; si index périmé, STOP et traiter PREP. Pas d'upgrade global. Noter versions et impact checkpoint guest (il ne couvre pas système). Ne pas installer en CLASS.
```bash
bash registry.sh preflight
```
Attendu REGISTRY_PREFLIGHT_OK ; vérifie références golden, absence cluster/conteneurs/volumes, port, dossiers CA et tags qualifiés. En cas d'écart STOP, sans suppression. Puis seulement avec autorisation et snapshot :
```bash
bash registry.sh create
```
Saisir CREER REGISTRE ; sudo demande éventuellement authentification ; htpasswd demande un mot de passe fictif UNIQUE choisi localement, jamais le mot de passe DaaS/compte réel. CA 90j, certificat 30j SAN IP ; vérifier validité couvrant 7–9/12. CA privée hors montage ; certs/auth montés read-only, volume dédié, image par ID verrouillé, port uniquement loopback 15000. Ne pas supposer que le port loopback prouve isolation complète de la VM. Si erreur, pas de relance create.
```bash
bash registry.sh verify
```
Attendu REGISTRY_EMPTY_TLS_AUTH_OK (TLS CA vérifiée, 401/200, catalogue vide, identité conteneur et port). Si démarrage pas encore prêt, examiner état et rejouer verify une fois seulement après diagnostic, pas create. Pas de -k. Le login Docker seul ne prouve pas validation TLS stricte.
## PREP — probe réel de distribution
Après verify vide, utiliser dépôt réservé prep/cloudshop-monolith:1.0 sur volume fraîchement créé. Ne jamais utiliser lab01/* en PREP. Une seule session de préparation, aucun concurrent. Vérifier que tag local PREP absent (preflight initial a exclu tags qualifiés), STOP si déjà présent ; ne pas relancer après échec sans diagnostic et contrôle du registre. Exécuter un groupe à la fois, arrêter si code non nul :
```bash
bash
umask 077
export DOCKER_CONFIG="$(mktemp -d "$HOME/.cloudshop-prep-client.XXXXXX")"
trap 'docker logout 127.0.0.1:15000 >/dev/null 2>&1 || true' EXIT
docker login 127.0.0.1:15000 --username cloudshop
```
Saisir au prompt seulement, ne jamais afficher config.json ou sortie brute d'auth. Puis :
```bash
docker tag cloudshop-monolith:1.0 127.0.0.1:15000/prep/cloudshop-monolith:1.0 &&
docker push 127.0.0.1:15000/prep/cloudshop-monolith:1.0 &&
docker pull 127.0.0.1:15000/prep/cloudshop-monolith:1.0
```
Comparer IDs et digest push/pull, relever temps ; cache possible, pas pull froid. Conserver PREP tag/dépôt pour éviter une suppression inutile. Le catalogue n'est plus vide après cette étape ; ne pas rejouer verify vide. 
```bash
docker image inspect cloudshop-monolith:1.0 127.0.0.1:15000/prep/cloudshop-monolith:1.0 --format '{{.Id}} {{.RepoDigests}}'
bash registry.sh target-monolith
bash registry.sh target-commandes
docker logout 127.0.0.1:15000
```
Les deux cibles CLASS doivent être libres (404 authentifiée et code d'erreur attendu, absence tag local) ; si erreur STOP. Après logout réussi seulement, contrôler sans afficher les valeurs que le client ne contient pas d'auth restante et aucun helper externe non maîtrisé, puis trap - EXIT et exit. En cas de logout échoué, garder trap, appeler formateur et traiter le client privé/helper sans exposer credential. Ne pas cloner cet état. Pas d'effacement automatique du dossier. 
## CLASS
Suivre TP FR S18/S23/S27/S30–34. am.sh start/build-v1/build-v11/retained sont des gardes lecture seule ; fallback-* nécessite confirmation et crée uniquement tag class-* absent. registry.sh target-* lecture contrôlée et fichier réponse temporaire privé supprimé sur sortie. Aucun secret dans arguments/Git. Les scripts ne prouvent pas l'isolation fournisseur. Temps et comportement réel à mesurer.
## Échec et rollback ciblé (formateur)
Aucune suppression automatique du registre ou des volumes. Noter étape échouée, état et heure, sans clé, htpasswd, mot de passe, config.json ou sortie contenant secret. Vérifier nom/ID du conteneur via docker inspect --type container --format '{{.Id}}' cloudshop-registry, comparer au fichier privé container.id si présent ; vérifier label training.cloudshop.role=registry, image, port et volume dédié. Si ID manquant/incohérent, ne pas supprimer par nom : demander revue/restore fournisseur. Vérifier les montages et contenu de la CA publique sans imprimer clés. Après accord, si ID exact confirmé, arrêter uniquement le conteneur identifié avec docker stop ID_REEL (remplacer par ID vérifié), conserver volume et CA pour diagnostic. Aucun prune, rm -rf, suppression de volume ou changement daemon. Retour arrière complet recommandé par restauration du snapshot fournisseur autorisé ; le checkpoint guest ne restaure ni CA système ni Docker. Contrôler après restore absence conteneurs/volumes/cluster, CA/clients secrets, cache/lock intact et état du pack. Ne pas cloner un état de répétition.
## Revalidation
Bash -n OK localement, simulation comportementale incomplète (timeouts). Aucun vrai Docker/DaaS/Registry. Les gardes ne valent pas une preuve de l'identité du fournisseur. Répéter création/erreurs/TLS/push/pull, droits et temps avant classe ; aucune preuve PASS actuellement.
