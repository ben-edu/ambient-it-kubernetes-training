# PREP — microservices (hors classe)
[PREPARED C02] Voir [contrat DaaS](../../consolidation/C02_DAAS_CONTRACT.md) et [scripts morning](../../../labs/day-01/morning/README.md). VM isolée Ubuntu 24.04, Docker local, monolithe 1.0 actif après S21, port 18081 libre, noms/réseau du TP absents. Source canonique ~/cloudshop-lab/labs/cloudshop, pack expurgé (C03 ouvert), aucun clone privé. Base amd64 épinglée python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df. Quatre références golden contrôlées par am.sh, jamais réétiquetées vers elles-mêmes, lock jamais réécrit. Build pédagogique sous cloudshop-catalogue:class-1.0, cloudshop-commandes:class-1.0 et :class-1.1 ; APP_VERSION et VERSION internes 1.0/1.1 inchangés. Le cache peut réutiliser toutes les couches, pas preuve de build froid.
## Fallback, uniquement après accord du formateur
Si build échoue, relever l'erreur et vérifier si tag partiel existe. Ne pas écraser un tag existant. Les modes ci-dessous contrôlent l'intégrité golden et exigent une confirmation saisie ; ne les lancer que pour la référence manquante :
```bash
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" fallback-catalogue
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" fallback-commandes-v1
bash "$HOME/cloudshop-lab/labs/day-01/morning/am.sh" fallback-commandes-v11
```
Le formateur choisit uniquement le mode nécessaire ; marquer NON BUILD et noter le recours à l'image de secours. La référence class-* pointe alors vers l'ID golden ; les étapes réseau, config et panne restent possibles. Ne pas assimiler tag à build. STOP si collision, pas de prune, pas de déconnexion ou suppression automatique.
## Revalidation
Durée, permissions, cache, IDs, Dockerfile source, état réel AM et pics DaaS restent ouverts. Vérifier les quatre tags après les builds et publications, puis avant création cluster. Aucun PASS nouveau. ENV-01 préservé.
