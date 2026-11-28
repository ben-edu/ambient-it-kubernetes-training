# Fiche apprenant — Diagnostic (S244–S246)
[DRAFT] 16:32–16:48, 16 min. VM exclusive, conserver les huit sessions précédentes et les preuves. Aucun changement de workload, aucune panne à provoquer.
## A — observer le chemin (6 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/diagnostic
export SESSION VSESSION SSESSION DSESSION LSESSION MSESSION TSESSION GSESSION
bash diagnostic.sh inspect
kubectl get nodes -o wide
kubectl -n cloudshop get deploy,pods,svc
kubectl -n cloudshop get pods --show-labels
kubectl -n cloudshop get endpointslices
```
Avant lancement vérifier kubeconfig dédié existant/non symlink et huit sessions originales. Si garde échoue, STOP (ne pas lancer les commandes suivantes). Comparez le selector du Service Commandes avec les labels et les targetRef/ready présentés par le script. Repérez le nœud d'un Pod. Les lectures ne sont pas simultanées ; noter les écarts.
## B — raisonner (5 min)
```bash
bash diagnostic.sh events
```
Cas pédagogique hypothétique : Catalogue n'atteint pas Commandes. Deux hypothèses, une lecture pour chacune. Dans vos sorties réelles, indiquez ce qui est observé ou non. Cas historique fourni par le formateur : 30 commandes réussies mais toutes vues sur un Pod (K3D-04a), puis 9/12/9 (K3D-04b). Que vérifier avant d'agir ? Exit 137 seul suffit-il à conclure OOM ? Ne pas afficher logs bruts, Secret, kubeconfig ou password. Pas de delete/patch/scale.
## C — conserver (5 min maximum)
Uniquement après accord formateur et si temps disponible :
```bash
bash diagnostic.sh final
```
Réutilise graf.sh final et les contrôles antérieurs, y compris tunnel local temporaire ; aucun nouveau workload. En cas d'échec, ne pas relancer ; si budget épuisé, ne pas lancer, noter PARTIEL et conserver l'état. Le retour J3_PM05_CHAIN_RETURNED n'est pas un PASS global ; relever verdicts logs/traces, API et déclaration navigateur séparément. Si interruption nécessaire, le formateur supervise fermeture du tunnel, jamais de kill générique. 
| Observation | Valeur constatée / statut |
|---|---|
| Nodes, version/runtime, contexte contrôlé | |
| Service/selector, label Pod, cible ready, nœud | |
| Hypothèse 1 / indice / prochaine lecture | |
| Hypothèse 2 / indice / prochaine lecture | |
| Événement/restart ou absence | |
| Cas historique : vérification proposée | |
| Gate final / état retenu / temps | |
À 16:48, passer à l'évaluation selon proposition de créneau (à valider) ; liens envoyés à 16h, satisfaction avant 17h. Ne pas interrompre un script en mutation (ici lecture/tunnel uniquement) sans formateur. Ne pas supprimer ressources ou sessions. Questions et satisfaction dans Digiforma selon consigne formateur. Aucun résultat individuel dans Git.
