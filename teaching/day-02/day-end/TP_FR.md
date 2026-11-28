# TP apprenant — Bilan J2 (S161)
[DRAFT] 16:52–16:58 (6 min). Garder le terminal B, kubeconfig dédié et SESSION du TP GitOps. Aucune nouvelle ressource, requête métier, modification, suppression ni redémarrage. 
## 1 — Lire l'état (2 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd "$HOME/cloudshop-lab/labs/day-02/day-end" && \
  test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
    test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
    bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
STOP si garde échoue. Vérifier la SESSION GitOps existante (pas celle release) avant les requêtes. Puis :
```bash
printf 'SESSION=%s\n' "$SESSION"
kubectl get nodes
kubectl get deploy,pods,svc -n cloudshop
kubectl get deploy,pods,svc -n cloudshop-gitops
kubectl get application -n argocd
```
SESSION est le dossier privé déjà créé pour GitOps. Si vide/inconnue, STOP et retrouver la valeur exacte dans vos notes avec le formateur, ne pas en créer une autre. -n sélectionne le namespace. Comparez les nombres réels et les statuts à vos relevés de fin de TP.
## 2 — Vérifier les objets (2 min)
```bash
bash check.sh "$SESSION"
```
Le script lit l'état de la VM et du cluster, les identités enregistrées, les objets temporaires ciblés, Argo/GitOps et Fluentd. Il ne fait aucun patch, exec, HTTP, wait ni correction. Relever les messages BASE_OBJECTS_MATCH, GITOPS_OBJECTS_MATCH, LOGGING_OBJECTS_MATCH et J2_END_OBJECTS_MATCH seulement s'ils apparaissent ; sinon STOP, conserver la sortie et appeler le formateur. Les vues API sont successives. LOGGING_OBJECTS_MATCH exige les objets Fluentd conformes et quatre Pods Ready ; si installation omise ou partielle, STOP. Cela ne reteste pas transport, seulement structure. 
## 3 — Relier les preuves (2 min)
Remplir avec les observations réelles du jour, pas les résultats attendus. OBSERVÉ / PARTIEL / NON OBSERVÉ et référence/écart pour chaque objectif.
| Objectif | Référence de votre preuve et résultat constaté | Statut |
|---|---|---|
| Logs : événement de source retrouvé au receiver (nombre de nodes observés) | | |
| Rollback : révision/template, version et commande | | |
| GitOps : R1→R2, SHA/replicas, drift acceptée et retour sans réparation | | |
| Canary/retrait des objets temporaires | | |
| État actuel (messages check, écarts, temps) | | |
Questions : pourquoi Ready ne prouve-t-il pas la collecte ? Undo restaure-t-il les données ? Synced Healthy suffit-il à prouver selfHeal ? Garder notes et session, cluster, cache, Argo, GitOps et Fluentd si conformes, tunnel fermé. Pas de nouvelle manipulation avant recontrôle J3. Si gate incomplet, reporter état exact et preuves manquantes au formateur ; le script J3 réutilise check.sh, aucun nouveau baseline ni contournement.
