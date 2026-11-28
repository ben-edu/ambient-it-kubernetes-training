# TP — Lire l'architecture du cluster (S52–S53)
[DRAFT] 14:55–15:05. Sur votre VM de formation uniquement, cluster créé au bloc précédent. Aucune création de workload, aucune modification de droits. Ne jamais afficher le kubeconfig.
## A — Vérifier la destination
Dans le terminal dédié (si nouveau terminal, reprendre le fichier existant S44, ne pas le recréer) :
```bash
test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
  bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
Si le contrôle échoue, STOP avant toute requête. Puis :
```bash
kubectl config current-context
kubectl cluster-info
```
Vérifier k3d-cloudshop-k8s et https://127.0.0.1:16443. Si différent ou erreur, arrêter et appeler le formateur.
## B — Interroger l'API
```bash
kubectl get --raw /version
kubectl auth can-i list nodes
```
--raw demande le chemin d'API indiqué. can-i demande une évaluation d'autorisation de votre identité via SelfSubjectAccessReview ; ne modifie ni RBAC ni workload. Noter gitVersion et la réponse yes/no, expliquer ce que chaque réponse vérifie. Ne pas changer les droits en cas de refus.
## C — Observer les nœuds et les Pods système
```bash
kubectl get nodes -o wide
kubectl get pods -n kube-system -o wide
```
-o wide ajoute des colonnes ; -n sélectionne le namespace. Relever CONTAINER-RUNTIME des nœuds, le nom et NODE d'un Pod CoreDNS, et son état READY. S'il y en a plusieurs, noter les lignes. Si le Pod n'a pas encore de NODE ou n'est pas prêt, noter l'écart et prévenir le formateur.
## À expliquer
Qui reçoit get nodes ? Qui décide du placement d'un Pod ? Qui demande au runtime de lancer ses conteneurs ? Pourquoi un apply accepté ne prouve-t-il pas que le service répond ?
Garder cluster et terminal pour J1-PM-04. Pas d'exécution de l'exemple app.yaml de S51.
