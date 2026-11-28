# TP apprenant — Retrouver CloudShop (S78)
[DRAFT] 09:10–09:15. Cinq minutes de lecture seule. La VM de formation est celle de la veille ; ne pas recréer le cluster, ne pas supprimer ni modifier d'objet.
## 1 — Vérifier la destination
Dans le terminal B de la VM Ubuntu, reprendre la session. Si un nouveau terminal a été ouvert :
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
```
Cette variable désigne le fichier de connexion existant, ne le recrée pas. Le script de garde est celui déjà utilisé au jour 1 :
```bash
test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
  bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
Si fichier absent, symlink, mauvais contexte ou guard en erreur, STOP et demander de l'aide. Ne pas contourner le guard, ne pas utiliser un autre cluster.
## 2 — Observer
```bash
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
```
-n sélectionne le namespace ; -o wide ajoute notamment les colonnes IP et NODE. Relever les vrais noms, READY, STATUS, RESTARTS et nœuds. Comparer à vos notes J1. Observer les noms et ClusterIP des Services. Une différence de nom de Pod peut être légitime ; une différence d'état attendu doit être signalée.
## 3 — Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Catalogue : READY / nom / nœud | |
| Commandes : READY / nom / nœud (3 lignes) | |
| Services : noms / types / ClusterIP | |
| Écart éventuel avec J1 | |
| Nombre réel de nœuds hébergeant les Pods CloudShop | |
Questions : à quoi sert un Pod ? Quel objet conserve la consigne de réplicas ? Est-ce que trois Pods impliquent trois machines physiques ? Cette lecture prouve-t-elle qu'une commande métier réussit ?
Ne pas recréer le kubeconfig. En PREP le formateur doit avoir validé le cache futur C03 ou identifié explicitement le parcours réduit ; aucune importation en CLASS pendant ce rappel. Conserver les notes et le terminal B pour J2-AM-02. Si l'état n'est pas conforme (Catalogue 1/1, Commandes 3/3, quatre Pods d'application prêts, deux Services ClusterIP), appeler le formateur sans reset ni correction improvisée.
