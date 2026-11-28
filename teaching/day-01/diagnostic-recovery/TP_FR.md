# TP apprenant — Auto-réparation contrôlée (S71–S73)
[DRAFT] 16:43–16:58, VM de formation dédiée uniquement. Garder le terminal A (tunnel) si fonctionnel ; travailler dans B. Ne supprimer qu'un seul Pod Commandes, une seule fois.
## 1 — Observer (S71, lecture seule)
```bash
test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
  bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
STOP si test ou guard échoue. Puis :
```bash
kubectl config current-context
kubectl cluster-info
```
Contexte k3d-cloudshop-k8s et API https://127.0.0.1:16443 ; sinon STOP.
```bash
cd ~/cloudshop-lab/labs/day-01/recovery
bash ../exposure/guard.sh
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
kubectl get endpointslices -n cloudshop
```
Le guard est en lecture seule. Départ requis : Catalogue 1/1, Commandes 3/3, deux Services ClusterIP, aucun Pod en suppression. Si différent, demander de l'aide. -n désigne le namespace ; -o wide ajoute notamment les nœuds et adresses. Noter les noms des quatre Pods, leurs nœuds et les trois destinations Commandes. Prédire : quels objets devraient changer ? Le nombre souhaité sera-t-il modifié ?
## 2 — Supprimer un Pod (S72, mutation ciblée)
```bash
bash recover-one.sh
```
Le script vérifie la destination, les propriétaires et l'état de départ. Saisir un nom exact proposé de Pod Commandes, puis la confirmation demandée SUPPRIMER suivie d'un espace et de ce nom. Sans confirmation exacte, arrêt. Le script recontrôle puis exécute une seule suppression normale :
```bash
kubectl delete pod NOM_REEL -n cloudshop --timeout=90s
```
Cette ligne est explicative : **ne pas la taper en plus du script**. Le timeout limite l'attente ; le script attend aussi le rollout et les endpoints. Pas de --force, pas de scale. Relever BEFORE/AFTER, nom/UID du Pod supprimé, nouveau nom/UID, nœuds et temps. Si erreur, attendre le formateur sans relancer.
## 3 — Vérifier (S73, lecture seule + commande simulée)
```bash
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get endpointslices -n cloudshop
bash ../deploy/check-order.sh
```
Comparer au relevé initial ; relever le résultat réel ORDER_HTTP et l'instance. Si le test interne échoue, ne pas relancer delete. Dans le navigateur Ubuntu DaaS, si A est actif, ouvrir http://127.0.0.1:18083/, sélectionner deux claviers, cliquer Commander. Noter le montant et l'instance effectivement affichés. Si le navigateur est indisponible, signaler séparément l'échec UI.
## Livrable apprenant
| Observation | Votre résultat |
|---|---|
| Nombre souhaité avant / après | |
| Noms des Pods Commandes avant | |
| Pod choisi (nom et UID) | |
| Noms après / nouveau UID et nœud | |
| Deux survivants et Catalogue conservés ? | |
| Endpoints prêts et Services | |
| Durée suppression + convergence des objets | |
| HTTP / total / version / instance du test interne | |
| Résultat navigateur | |
Qu'est-ce qui explique le nouveau Pod ? Ce test permet-il d'affirmer que le service n'a jamais été interrompu ? Argumenter avec les observations, pas avec une supposition. Conserver les objets et le cluster pour J2. À la fin de S74, fermer le tunnel A par Ctrl+C seulement s'il est actif, vérifier que le port local 18083 est libéré (ss -lntH 'sport = :18083'), ne pas tuer un listener inconnu. Garder B et le kubeconfig ; ne pas supprimer de namespace ni redémarrer la VM. Import des images futures = PREP séparée, jamais un travail caché pendant la pause.
