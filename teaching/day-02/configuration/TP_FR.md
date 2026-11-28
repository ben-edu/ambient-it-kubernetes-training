# TP apprenant — ConfigMaps et Secrets (S89–S95)
[DRAFT] 10:00–10:35, VM de formation dédiée, terminal B. Une étape à la fois ; après chaque commande vérifier le résultat, STOP si erreur. Ne jamais utiliser un vrai secret. Les seuls objets temporaires autorisés sont cloudshop-config, cloudshop-training-secret, cloudshop-secret-probe. Ne pas changer Commandes, les Services ni le cluster.
## 1 — Point de départ (S89, 4 min)
Si le tunnel Catalogue est actif dans A, Ctrl+C dans A (ne ferme que le tunnel). Travailler dans B avec KUBECONFIG dédié déjà exporté. Si nouveau terminal, export KUBECONFIG="$HOME/.cloudshop-kubeconfig".
```bash
cd "$HOME/cloudshop-lab/labs/day-02/configuration" && \
  test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && bash guard-start.sh
```
STOP si le bloc échoue. Puis :
```bash
bash show-message.sh
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
```
Le premier script contrôle la destination, les objets initiaux et l'absence des noms temporaires ; aucun changement. Si garde KO, ne pas continuer. Le second script lit /info dans le seul Pod Catalogue actif prêt ; noter message, version, nom, UID, nœud, imageID ; garder noms Commandes et ClusterIP des Services. Attendu initial : Bienvenue dans CloudShop, version 1.0, 1 Catalogue/3 Commandes, deux Services.
## 2 — Configuration A (S90, 6 min)
```bash
cat config-a.yaml
kubectl create --save-config -f config-a.yaml
kubectl get cm cloudshop-config -n cloudshop
kubectl get cm cloudshop-config -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
cat catalogue-config.patch.yaml
```
Lire kind, metadata, data, puis le template et configMapKeyRef. cm abrège ConfigMap, -f indique un fichier. Create refuse une collision ; --save-config enregistre la configuration déclarée pour apply ultérieur. Noter UID de la ConfigMap créée (CM_UID). Appliquer le patch stratégique à Catalogue uniquement :
```bash
kubectl patch deploy/catalogue -n cloudshop --type=strategic --patch-file catalogue-config.patch.yaml
kubectl rollout status deploy/catalogue -n cloudshop --timeout=90s
kubectl describe deploy catalogue -n cloudshop
bash show-message.sh
```
--type=strategic fusionne les champs gérés du template selon les règles de Kubernetes ; --patch-file fournit le fichier. Vérifier ORDERS_URL inchangé et SHOP_MESSAGE référencé depuis cloudshop-config. Rollout status attend la convergence ; --timeout borne l'attente. Noter la nouvelle identité et l'imageID. Attendu message A et version 1.0 ; sinon STOP.
## 3 — ConfigMap B sans remplacement (S91, 5 min)
Prédire le message de l'ancien Pod avant la commande. Relire le UID de la ConfigMap et le comparer à CM_UID ; STOP si différent. L'objet B doit être celui créé en A, pas un objet tiers.
```bash
cat config-b.yaml
kubectl apply -f config-b.yaml
kubectl get cm cloudshop-config -n cloudshop -o yaml
bash show-message.sh
```
Ce ConfigMap ne contient qu'un message non sensible. Relever valeur de l'objet et valeur de /info. Comparer UID au relevé A. Si le Pod a changé de façon inattendue, signaler : la comparaison n'est plus contrôlée. Pas de nouveau patch ou delete.
## 4 — Remplacement Catalogue (S92, 5 min)
```bash
kubectl rollout restart deploy/catalogue -n cloudshop
kubectl rollout status deploy/catalogue -n cloudshop --timeout=90s
bash show-message.sh
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
```
Restart du Deployment déclenche un remplacement par son template, pas un rebuild. Noter UID, message, version et imageID ; comparer avec A et le départ. Commandes et les Services doivent rester inchangés. Aucun deuxième restart en cas d'erreur. Aucun test de disponibilité continue.
## 5 — Secret factice (S93, 4 min)
La chaîne suivante est **publiquement fictive** et ne donne accès à aucun système. Ne jamais substituer un mot de passe réel.
```bash
kubectl create secret generic cloudshop-training-secret -n cloudshop --from-literal=LAB_TOKEN=DEMO_NOT_A_CREDENTIAL
kubectl get secret -n cloudshop
kubectl get secret cloudshop-training-secret -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
```
generic crée un Secret Opaque ; --from-literal fournit ici une paire clé=valeur fictive. Noter nom/type/nombre de données et UID de création (SECRET_UID), sans valeur. Si collision, STOP. Ne pas afficher les valeurs avec YAML/JSON, decode ou env.
## 6 — Vérifier l'injection (S94, 5 min)
```bash
cat secret-probe.yaml
kubectl create -f secret-probe.yaml
kubectl get pod cloudshop-secret-probe -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
kubectl wait --for=jsonpath='{.status.phase}'=Succeeded pod/cloudshop-secret-probe -n cloudshop --timeout=60s
kubectl logs cloudshop-secret-probe -n cloudshop
kubectl get pod cloudshop-secret-probe -n cloudshop
```
Lire secretKeyRef et volume Secret. Le Pod n'est pas un service CloudShop ; il exécute une tâche courte sans nouveau pull, avec une image présente. wait attend la phase Succeeded avec limite 60 s. Relever UID de création (PROBE_UID), marqueur et état ; Completed est normal si terminé avec succès. Si échec, conserver sortie et appeler le formateur sans recréer.
## 7 — Retour configuration initiale (S95, 6 min)
Continuer uniquement après étapes précédentes conformes, objets temporaires identifiés comme créés par ce TP, et accord oral du formateur. Si reprise après interruption, diagnostiquer d'abord, ne pas dérouler ces commandes à l'aveugle.
```bash
kubectl set env deploy/catalogue SHOP_MESSAGE- -n cloudshop
kubectl rollout status deploy/catalogue -n cloudshop --timeout=90s
kubectl describe deploy catalogue -n cloudshop
bash show-message.sh
```
Le suffixe - retire seulement SHOP_MESSAGE. Vérifier référence absente du template, ORDERS_URL conservé, message par défaut revenu. Avant chaque suppression, relire et comparer UID avec celui noté lors de la création (PROBE_UID, SECRET_UID, CM_UID). Vérifier que le Pod probe est fini et qu'aucun autre Pod/template n'utilise ces objets. Si identité/référence incertaine, STOP. Contrôle successif non atomique, VM exclusive. Puis supprimer précisément les objets temporaires un par un, uniquement après accord :
```bash
kubectl delete pod cloudshop-secret-probe -n cloudshop --timeout=60s
kubectl delete secret cloudshop-training-secret -n cloudshop --timeout=60s
kubectl delete cm cloudshop-config -n cloudshop --timeout=60s
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
kubectl get endpointslices -n cloudshop
bash ../../day-01/deploy/check-order.sh
```
Vérifier que les trois objets ont été supprimés par les sorties, que Catalogue/Commandes sont prêts et que l'ordre simulé réussit. Comparer noms des Commandes et ClusterIP à vos notes. Ne pas réappliquer cloudshop-initial.yaml complet, ne pas faire de reset. Laisser tunnel fermé, cluster et fichiers en place pour J2-AM-04. Si le temps manque, signaler clôture incomplète ; ne pas passer à la mutation suivante.
## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Initial : message/version/UID/imageID, noms Commandes, Services | |
| A après patch : référence et ORDERS_URL, message/UID/imageID | |
| B dans ConfigMap, message et UID du Pod avant restart | |
| Après restart : message, UID, version, imageID | |
| ConfigMap/Secret/Probe : UID création et vérification avant retrait (pas de valeur) | |
| Probe : phase / marqueur (pas de valeur) | |
| Retour : message, état, objets supprimés, Commandes et Services | |
| HTTP/total/version/instance, temps et écarts | |
Questions : créer un ConfigMap suffit-il pour modifier un Pod ? Pourquoi A peut-il subsister ? Quand un volume monté est-il actualisé ? Base64 est-il un chiffrement ? Le marqueur du probe démontre-t-il le chiffrement au repos ?
