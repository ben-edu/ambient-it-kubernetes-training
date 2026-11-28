# TP apprenant — Volumes, PV/PVC (S169–S175)
[DRAFT] 09:30–10:05, 35 min prévues. VM exclusive dédiée, terminal B, SESSION GitOps existante. Garde J3-AM-01 conforme. Données fictives, aucune exposition, ne supprimer ni PVC ni PV ni namespace. STOP sur écart, conserver sorties et session, appeler le formateur. 
## 1 — Demander du stockage (S169, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/volumes
VSESSION=$(mktemp -d "$HOME/volumes.XXXXXX") && printf '%s\n' "$VSESSION"
```
STOP si mktemp échoue, vérifier SESSION GitOps réelle et kubeconfig dédié régulier non symlink. Puis :
```bash
cat pvc.yaml
bash volume.sh claim "$SESSION" "$VSESSION"
kubectl get pvc -n cloudshop-volumes
kubectl get pv
```
VSESSION est un dossier privé distinct de SESSION ; conserver les deux. Identifier class, capacité, mode d'accès. Après garde et accord formateur, taper CREER VOLUMES ; le script exécute kubectl create namespace cloudshop-volumes puis kubectl create -f pvc.yaml et consigne les UID. Create refuse une collision ; -f indique un fichier. Prédire le statut sans consommateur. Noter le vrai résultat PVC_PENDING, le nombre de PV et les UID. Ne pas créer un deuxième claim si écart. Pending est l'attendu de cette StorageClass WaitForFirstConsumer avec absence de consommateur ; un autre mode peut se comporter autrement. 
## 2 — Créer le consommateur (S170, 5 min)
```bash
cat deployment.yaml
date -u +%FT%TZ
bash volume.sh deploy "$SESSION" "$VSESSION"
kubectl get deploy,pods -n cloudshop-volumes
```
Identifier replicas, image/commande, volumes, volumeMounts, chemin du claim et emptyDir, identité et readiness. Après accord, CREER POD VOLUMES ; le script vérifie puis crée le Deployment avec kubectl create -f deployment.yaml. Il ne lance pas un serveur HTTP. Relever UID et état. Ne pas modifier nodeName ni StorageClass.
## 3 — Observer le binding (S171, 5 min)
```bash
bash volume.sh bound "$SESSION" "$VSESSION"
date -u +%FT%TZ
kubectl get pvc,pods -n cloudshop-volumes -o wide
kubectl get pv
```
Le mode bound attend et contrôle le binding, les propriétaires et le Pod Ready ; BOUND_BEFORE contient le vrai nom/UID Pod, UID PVC/PV, nom PV, nœud, affinité et contrôleurs. -o wide ajoute des colonnes. Identifier le PV à partir de VOLUME du claim. Dans la sortie BOUND_BEFORE, relever pv_name. Pour lire son objet, remplacer NOM_PV par le nom réel, ne pas copier ce placeholder :
```bash
kubectl describe pv NOM_PV
```
Repérer claim, node affinity, capacité et policy. Si attente ou écart, STOP avant écriture.
## 4 — Écrire et lire les deux fichiers (S172, 5 min)
Prédire ce qui restera après remplacement du Pod.
```bash
bash volume.sh write "$SESSION" "$VSESSION"
```
Lire ACTION : kubectl exec -n cloudshop-volumes sur le Pod réel, -c test sélectionne le conteneur, -- sépare la commande, sh -ec exécute une suite de commandes avec arrêt sur erreur ; test ! -e empêche l'écrasement, printf avec > écrit, cat relit. Le script génère un marqueur unique, écrit /data/marker.txt et /temporaire/marker.txt et relit les deux. Relever FILES_WRITE ; conserver la valeur. Si erreur ne pas réexécuter write, ne pas corriger avec chmod.
## 5 — Remplacer un seul Pod (S173, 5 min)
```bash
date -u +%FT%TZ
bash volume.sh replace "$SESSION" "$VSESSION"
kubectl get pods -n cloudshop-volumes -o wide
```
Après contrôle des deux fichiers/identité et accord, confirmer SUPPRIMER suivi du nom exact affiché du Pod. Le script enregistre la tentative puis exécute une suppression normale kubectl delete pod NOM_REEL -n cloudshop-volumes --timeout=90s. NOM_REEL est illustratif, ne pas exécuter une deuxième suppression. Le timeout borne une attente de la commande, pas la réconciliation. Aucun force, aucun delete PVC/PV/namespace.
## 6 — Lire après remplacement (S174, 5 min)
```bash
bash volume.sh verify "$SESSION" "$VSESSION"
date -u +%FT%TZ
kubectl get pvc,pods -n cloudshop-volumes -o wide
kubectl get pv
```
Comparez BOUND_BEFORE et BOUND_AFTER : nom/UID Pod et identités du PVC/PV, nœud et affinité. Lire FILES_AFTER : le script lit le fichier persistant et teste l'absence du fichier temporaire sans écrire. Noter PERSISTENCE_FILES_MATCH seulement s'il apparaît ; une erreur n'autorise pas une réparation pour fabriquer le résultat.
## 7 — Conserver l'état (S175, 5 min)
```bash
bash volume.sh final "$SESSION" "$VSESSION"
free -h
df -h /
```
Contrôle final structurel base J2 et lecture fichiers ; J3_AM02_OBJECTS_FILES_MATCH uniquement si constaté. Relever mémoire disponible, disque libre et durées réelles (pas quota ni temps d'indisponibilité). Noter chemin VSESSION exact et identités ; aucune preuve de sauvegarde ou de survie à perte de nœud/VM. Conserver le Deployment, le Pod, le PVC/PV et VSESSION, le cluster et ressources J2, tunnel fermé. Ne rien supprimer. 
| Observation | Valeur réelle |
|---|---|
| Garde, SESSION/VSESSION, UID namespace/PVC, Pending/absence PV | |
| UID Deployment et temps création/binding, nom/UID Pod avant | |
| PV nom/UID, class, claimRef, policy, capacité, node/affinité | |
| Deux fichiers avant, marqueur exact, FILES_WRITE | |
| Cible delete et réponse, temps | |
| Pod nom/UID après, PVC/PV/node comparés, FILES_AFTER | |
| Marqueur de fin, ressources VM, écarts et durée | |
Questions : rôle PV/PVC/StorageClass ? Pourquoi Pending avant Pod ? RWO signifie-t-il un seul Pod ? Supprimer PVC est-il sans risque ? Que prouve précisément votre expérience ? RWO = accès lecture-écriture depuis un seul nœud, pas nécessairement un seul Pod ; ni Delete ni Retain ne remplacent une sauvegarde.
