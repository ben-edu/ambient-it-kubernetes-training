# PREP — LAB-01 (hors classe)
[PREPARED C02] Référence active [contrat DaaS](../../consolidation/C02_DAAS_CONTRACT.md). VM de chaque stagiaire isolée, Docker local version 29.10.0, Bash, curl, iproute2, groupe docker effectif (privilèges élevés), navigateur dans DaaS en priorité, SSH uniquement si validé. Pas de production. Vérifier l'accès réel de chaque inscrit et une VM formateur distincte ; capacité cible quatre apprenants, trois inscrits confirmés au 27/11, effectif final ouvert.
## Distribution
Le master ENV03 possède le cache 19 images de l'ancienne préparation ; le pack C03 est construit et vérifié dans GitHub, mais son installation sur DaaS n'est pas réalisée. Les quatre images CloudShop golden sont identifiées par le lock LOCAL de cette VM, pas par l'ID historique ENV-01. Ne pas refaire cache-daas-lab-images.sh, ne pas charger une archive par-dessus un tag golden, ne pas modifier versions.lock.json. Si image/lock manquant, STOP et restaurer/provisionner selon procédure approuvée. Pull public python:3.12-slim-bookworm en classe (tag mutable) distinct de la base épinglée déjà en cache ; recontrôler golden avant transition. Si réseau absent, montrer la base locale, noter NON PULL. [OBSERVED ENV-01] pull 11.568s, ancien ID monolithe corrigé sha256:7d02baff8247b8712e083210a929cdf4d19acfdf4cf130caea61b48fefbb18a3 ; valeurs historiques seulement, archive save/load non prouvée.
## Prévol
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" start
docker version
docker image inspect cloudshop-monolith:1.0 --format '{{.Id}} {{.Config.User}}'
docker ps -a --filter 'name=^/cloudshop-monolith$'
ss -lntH 'sport = :18080'
```
Contrôles en lecture ; si collision, STOP. Le registre local PREP peut exister avec état vérifié, aucune application active, cluster absent. Les conteneurs ne sont créés que pendant CLASS. Vérifier navigateur Ubuntu DaaS et requêtes curl sans proxy ; tunnel facultatif après preuve SSH, aucun port public.
## Répétition ciblée
Collecter CS-02 manquant : exec id/VERSION, inspect avant/après, stop, curl 000/exit, start et health/commande 200, même ID ; distinguer durées des commandes et disponibilité. Laisser monolithe actif pour J1-AM-05. Aucun PASS ni dimensionnement nouveau.
