# TP apprenant — StatefulSet (S179–S183)
[DRAFT] 10:20–10:45 (25 min prévues). VM exclusive dédiée, terminal B. SESSION GitOps et VSESSION de J3-AM-02 réelles et conservées. Données fictives, aucune exposition externe, aucune suppression de PVC/PV/namespace. En cas d'écart ou temps dépassé : STOP, conserver sorties/sessions, demander formateur, aucune relance aveugle.
## 1 — Déclarer (S179, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/stateful
SSESSION=$(mktemp -d "$HOME/stateful.XXXXXX") && printf '%s\n' "$SSESSION"
```
STOP si échec ; retrouver SESSION et VSESSION originales, vérifier kubeconfig dédié régulier non symlink. Puis :
```bash
cat stateful.yaml
date -u +%FT%TZ
bash stateful.sh create "$SESSION" "$VSESSION" "$SSESSION"
```
Identifier clusterIP, selector, serviceName, replicas, podManagementPolicy, persistentVolumeClaimRetentionPolicy et volumeClaimTemplates. Retain du StatefulSet concerne conservation des claims lors de scale/delete du contrôleur ; le PV conserve la reclaim policy Delete. Ne pas supprimer un claim. SSESSION est un dossier privé neuf ; ne recréer ni SESSION ni VSESSION. Après garde et accord formateur, taper CREER STOCKAGE. Le script contrôle le volume précédent et cache, crée le namespace, puis chaque objet du YAML séparément avec kubectl create -f - (-f désigne le fichier, - désigne l'entrée standard), consigne UID de namespace/Service/StatefulSet. Relever CREATED. 
## 2 — Observer (S180, 5 min)
```bash
bash stateful.sh bound "$SESSION" "$VSESSION" "$SSESSION"
date -u +%FT%TZ
kubectl get sts,pods,pvc,svc -n cloudshop-storage -o wide
kubectl get endpointslices -n cloudshop-storage
kubectl get pv
```
sts est le raccourci de StatefulSet, -o wide affiche plus de colonnes. Identifier les noms des Pods et claims, les PV associés, les nœuds réels et les IP. STATEFUL_BEFORE enregistre les identités et la révision, le script vérifie les endpoints et l'ancien volume. Attendre la conformité avant écriture. Prédire les différences de noms/UID et de données après remplacement d'un Pod.
## 3 — Écrire et accéder par DNS (S181, 5 min)
```bash
bash stateful.sh write "$SESSION" "$VSESSION" "$SSESSION"
```
Lire ACTION : kubectl exec dans le Pod réel, -c test sélectionne le conteneur, -- sépare la commande, sh -ec exécute et arrête sur erreur, test ! -e évite d'écraser, printf avec > écrit, cat relit. Noter les deux valeurs FILE. Le script résout depuis l'autre Pod les FQDN stockage-0.stockage.cloudshop-storage.svc.cluster.local et stockage-1.stockage.cloudshop-storage.svc.cluster.local, puis fait un GET HTTP interne de /marker.txt. Pour chaque DNS_HTTP, relever source, nom complet, IP résolue, code HTTP et contenu. Comparer à STATEFUL_BEFORE. Aucun test externe ni port-forward. Deux fichiers distincts et deux requêtes croisées démontrent identité et accès direct, pas réplication des fichiers.
## 4 — Remplacer un seul Pod (S182, 5 min)
```bash
date -u +%FT%TZ
bash stateful.sh replace "$SESSION" "$VSESSION" "$SSESSION"
kubectl get pods -n cloudshop-storage -o wide
```
Après contrôle de l'état et des fichiers, accord formateur et confirmation SUPPRIMER stockage-0, le script enregistre la tentative puis exécute kubectl delete pod stockage-0 -n cloudshop-storage --timeout=90s. Ne pas exécuter une deuxième suppression ; ne pas forcer. Le timeout ne garantit pas la durée de récupération. Notez les sorties réelles.
## 5 — Vérifier et conserver (S183, 5 min)
```bash
bash stateful.sh final "$SESSION" "$VSESSION" "$SSESSION"
date -u +%FT%TZ
kubectl get sts,pods,pvc,svc -n cloudshop-storage -o wide
kubectl get pv
free -h
df -h /
```
Comparer STATEFUL_BEFORE/STATEFUL_AFTER : noms, UID, IP, node, claim/PV nom et UID. Comparer FILE et DNS_HTTP avant/après, aucune réécriture après remplacement. Relever STATEFUL_IDENTITY_FILES_DNS_MATCH uniquement si réellement affiché. Garder les deux workloads de stockage, trois PVC/PV, Service headless, SESSION/VSESSION/SSESSION, base J2 et tunnel fermé. 
| Observation | Valeur réelle |
|---|---|
| Gardes et UID namespace/Service/StatefulSet | |
| Pod 0 / 1 : nom, UID, IP, node, PVC/PV nom et UID avant | |
| Deux FILE et deux DNS_HTTP avant | |
| Cible et réponse delete, temps | |
| Pod 0 / 1 : identités après, FILE et DNS_HTTP | |
| Ancien volume conservé, marqueur final, RAM/disque, durée/écart | |
Questions : pourquoi même nom ne signifie pas même objet ? Quelle différence entre headless et ClusterIP normal ? Pourquoi deux claims ? Deux replicas prouvent-ils une réplication ? Quelles limites du stockage local ?
