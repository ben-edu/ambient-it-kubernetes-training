# TP apprenant — Déployer et explorer CloudShop (S56–S61)
[DRAFT] 15:15–15:55. Uniquement VM Ambient IT dédiée, cluster du TP précédent. Conserver les conteneurs Docker du matin. Ne pas lancer avant autorisation du formateur. Aucune commande de suppression.
## A — Préparer les images (S56)
Vérifier la destination sans contacter un autre cluster :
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
Attendre k3d-cloudshop-k8s et API https://127.0.0.1:16443. Sinon STOP.
```bash
cd "$HOME/cloudshop-lab/labs/day-01/deploy" && bash import-images.sh
```
Le script contrôle les images source puis les importe dans les trois nœuds. Relever les références vérifiées, la durée et le marqueur final. Ne poursuivre que si CLASS_IMAGES_IMPORTED. Aucune création de Pod à cette étape.
## B — Créer le namespace (S57)
```bash
kubectl create namespace cloudshop
kubectl get namespaces
kubectl get pods -n cloudshop
```
Si create échoue, arrêter. Quel namespace est nouveau ? Combien de Pods s'y trouvent avant apply ?
## C — Déployer (S58)
```bash
cat ../kubernetes/cloudshop-initial.yaml
```
Repérer les trois documents, les deux images, replicas, imagePullPolicy et ORDERS_URL. Ne pas modifier le fichier.
```bash
kubectl apply -f ../kubernetes/cloudshop-initial.yaml
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop
```
-f indique le fichier ; -n sélectionne le namespace. Observer les objets créés puis l'état Ready ; ne pas confondre created et Ready. Si apply échoue ou une erreur Pod persiste, arrêter et demander de l'aide.
## D — Explorer (S59)
```bash
kubectl get rs -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl describe deployment catalogue -n cloudshop
```
rs = ReplicaSet ; wide ajoute les détails dont NODE. Noter les noms des Deployment, ReplicaSet et Pod, leur Ready et la colonne NODE. Les deux Pods sont-ils sur le même nœud ou sur deux nœuds différents ? Compter les nœuds distincts hébergeant un Pod CloudShop Ready ; si un seul, création valide mais critère de placement multi-nœud non démontré. Ne pas changer leur placement.
## E — Vérifier la commande interne (S60)
Prédire le total en centimes pour deux claviers à 25 €.
```bash
bash check-order.sh
```
Le test s'exécute depuis le Pod Catalogue, pas depuis la VM hôte. Relever DNS_COMMANDES, PRODUCTS, ORDER_HTTP, total_cents, order_version et marqueur final. En cas d'échec, conserver sortie et demander de l'aide. Aucun Service Catalogue ni navigateur dans ce TP.
## F — Logs et exec (S61)
```bash
kubectl logs -n cloudshop deploy/catalogue --tail=20
kubectl logs -n cloudshop deploy/commandes --tail=20
kubectl exec -n cloudshop deploy/catalogue -- hostname
```
--tail limite les dernières lignes ; -- sépare la commande hostname des options de kubectl. Repérer les lignes POST dans les logs et comparer hostname au nom du Pod. Si elles ne sont pas dans les 20 dernières lignes, demander de l'aide. 
### Livrable
Temps import et déploiement, deux noms de Pods/Ready/NODE, total prédit et résultat réel, une ligne POST de chaque service, résultat hostname et différence logs/exec. Ne pas partager de kubeconfig ni de secret. Garder cluster, namespace, Deployments, Service commandes, images et terminal pour J1-PM-05.

[Fiche commandes](../COMMANDS_PM_FR.md). Les tags class-* de la matinée ne sont pas les tags golden du manifeste Kubernetes. Ne pas confondre logs et traces distribuées (J3).
