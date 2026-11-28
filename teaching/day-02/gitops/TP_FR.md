# TP apprenant — GitOps avec Argo CD (S152–S158)
[DRAFT] 16:10–16:45, VM dédiée isolée, terminal B, tunnel A fermé. Aucun token/clé Git ni écriture vers GitHub. Clone et repo-server nécessitent HTTPS sortant réel ; images préchargées ne signifient pas GitOps hors ligne. Images Argo mises en cache et importées hors classe. Ne modifier ni les Deployments ni les Services de cloudshop. Ne pas publier Argo CD ; ne pas lire ses secrets. En cas d'écart : STOP, conserver SESSION et sorties, appeler formateur ; pas de réinstallation/patch répété/force/reset.
R1 = 70d6dfd50ce2437d1be3be759346b0ee83a65740 (replicas 1) ; R2 = fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241 (replicas 2). Deux commits existants, pas de push pendant le TP.

## 1 — Contrôler et préparer (S152, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-02/gitops/classroom
SESSION=$(mktemp -d "$HOME/gitops.XXXXXX") && printf '%s\n' "$SESSION"
```
STOP si le dossier n'a pas été créé ; conserver le chemin RELEASE_SESSION et ses preuves. Vérifier kubeconfig existant/non symlink. Puis :
```bash
bash gitops.sh start "$SESSION"
```
STOP si erreur ou absence GITOPS_START_OK. Seulement après succès :
```bash
MANIFEST="$SESSION/argocd-offline.yaml"
```
mktemp crée un dossier privé ; garder SESSION et MANIFEST dans B. Start contrôle la base et l'absence des objets du TP, vérifie le cache et le manifeste, clone le dépôt public sans checkout, contrôle les deux blobs et affiche git diff ; prépare la copie locale Never et enregistre snapshot. Prédire la modification visible dans le diff. Attendre GITOPS_START_OK avant mutation. 
```bash
git -C "$SESSION/repo" log --oneline -5
git -C "$SESSION/repo" diff 70d6dfd50ce2437d1be3be759346b0ee83a65740 fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241 -- workloads/commandes.yaml
```
-C sélectionne le répertoire du clone ; log affiche l'historique local, diff compare exactement deux commits et le chemin après --. Ne pas choisir main à la place du SHA.

## 2 — Installer Argo CD (S153, 5 min)
Après accord formateur, garde conforme et absence de collision, contrôler copie MANIFEST de la SESSION (fichier régulier, non symlink) et vérifier que l'isolation autorise l'installation cluster-wide. Relever heure UTC :
```bash
date -u +%FT%TZ
kubectl create namespace argocd
kubectl apply --server-side -n argocd -f "$MANIFEST"
kubectl -n argocd rollout status statefulset/argocd-application-controller --timeout=180s
kubectl -n argocd wait --for=condition=Available deployment --all --timeout=180s
bash gitops.sh ready "$SESSION"
kubectl get pods,svc -n argocd -o wide
date -u +%FT%TZ
```
--server-side applique le manifeste déclaratif via l'API avec gestion des champs ; pas de --force-conflicts. Le fichier local vérifié est dérivé du manifeste officiel, images Never. wait --for condition=Available attend tous les Deployments du namespace ; rollout status attend le StatefulSet. Relever noms, nombre, nodes, états, types des Services et durée réelle. Les deux attentes 180s sont distinctes : le créneau de 5 min n'est pas garanti, mesurer sans couper les contrôles. Si une installation partielle ou timeout, STOP, ne pas refaire apply. Aucun accès UI ni port publié. 

## 3 — Déclarer le projet et l'Application (S154, 5 min)
```bash
cat application.yaml
```
Identifier sourceRepos, destinations, types autorisés, repoURL, path, targetRevision, project, destination et syncPolicy. Prédire l'état souhaité. Après validation Argo et accord :
```bash
kubectl create namespace cloudshop-gitops
kubectl create -f application.yaml
kubectl get appproject,application -n argocd
```
Create déclare AppProject et Application ; le contrôleur Argo doit créer le workload. Ne pas appliquer workloads/commandes.yaml. Si création partielle, garder objets/UID, STOP. 

## 4 — Vérifier R1 (S155, 5 min)
```bash
bash gitops.sh initial "$SESSION"
kubectl get application cloudshop-gitops -n argocd
kubectl get deploy,pods,svc -n cloudshop-gitops -o wide
```
Initial attend SHA complet R1, état Synced Healthy, ressources/ownership/endpoints, réponse métier directe du Service GitOps ; enregistre UID et ClusterIP, compare base. Relever GITOPS_STATE, BASE_UNCHANGED, identité et résultat HTTP. Le POST fictif est direct vers API interne du workload GitOps depuis un processus exec dans Catalogue ; pas passage par UI ou code HTTP Catalogue.

## 5 — Choisir R2 (S156, 5 min)
Prédire ce qui change dans le Deployment et ce qui reste stable. Après accord, si R1 conforme :
```bash
date -u +%FT%TZ
bash gitops.sh advance "$SESSION"
date -u +%FT%TZ
kubectl get application cloudshop-gitops -n argocd
kubectl get deploy,pods,svc -n cloudshop-gitops -o wide
```
Advance vérifie R1/UID puis affiche le JSON Patch : test UID/resourceVersion/targetRevision et replace targetRevision par R2. Ne pas lancer un second patch à partir de la sortie. Auto-sync doit synchroniser les manifests depuis Git. Relever SHA, statut, réplicas/endpoints, identités et HTTP, dates, éventuellement transition observée. Ne pas appliquer le workload ni le scale manuellement ; échec = STOP.

## 6 — Dérive et self-heal (S157, 5 min)
Prédire la réaction d'Argo si Git reste à R2 et le Deployment de TP demande un seul replica. Après accord et état R2 vérifié :
```bash
date -u +%FT%TZ
bash gitops.sh drift "$SESSION"
date -u +%FT%TZ
kubectl get application cloudshop-gitops -n argocd
kubectl get deploy,pods,svc -n cloudshop-gitops -o wide
```
Le script contrôle la cible GitOps, teste UID/RV/valeur2 puis remplace /spec/replicas par1. DRIFT_ACCEPTED prouve que l'API a accepté la consigne à1. Aucun scale/patch correctif dans le mode ; attendre la réconciliation. Relever retour à 2 et même SHA/identités, ordre réel, durée et transition effectivement vue. Ne pas annoncer OutOfSync ou disparition d'un Pod si non observés. Si échec, STOP, aucune correction manuelle sans formateur.

## 7 — Contrôle final (S158, 5 min)
```bash
bash gitops.sh final "$SESSION"
kubectl get deploy,pods,svc -n cloudshop
kubectl get deploy,pods,svc -n cloudshop-gitops
kubectl get pods,svc -n argocd
kubectl get pods,svc -n cloudshop-logging -o wide
```
Comparer état réel et baseline, contrat métier dans les deux namespaces, état Fluentd. Conserver Argo CD et Application R2, cluster, images, Services, session et preuves, tunnel fermé. Noter le chemin SESSION GitOps exact (différent de RELEASE_SESSION), ne jamais reconstruire baseline.json/ids.json en cas de perte. Si Fluentd n'est pas structurellement conforme, signaler que S161/J3 ne peuvent pas réussir nominalement. Le collecteur actuel ne couvre pas cloudshop-gitops ; ne pas modifier Fluentd maintenant.
## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| SESSION, garde, SHA manifest, cache et diff Git | |
| Installation Argo : durée, Pods, Services et écarts | |
| AppProject/Application : source, cible, policy, UID | |
| R1 : SHA, Sync/Health, replicas, endpoints, UID/IP, ordre | |
| R2 : patch, SHA, Sync/Health, replicas, endpoints, UID/IP, ordre, temps | |
| Dérive : réponse API, même SHA, retour, temps, transition observée ou non | |
| Final : base et workload GitOps, Fluentd, état/limites, durée réelle | |
Questions : rôle repo-server/controller ? Différence Synced/Healthy ? Auto-sync vs selfHeal vs prune ? Quelle différence entre sélectionner R2 et publier un nouveau commit sur une branche suivie ? Quel rôle garde le Deployment controller ? Ne recopier aucun attendu comme résultat réel.
