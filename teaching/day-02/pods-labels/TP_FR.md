# TP apprenant — Pods, interaction et Labels (S81–S85)
[DRAFT] 09:25–09:45, VM de formation dédiée et terminal B. Objectif : retrouver et examiner les Pods déjà déployés. Aucun changement de label, de Service, de Deployment ou d'image ; exec se limite à lire un fichier. État de départ : contrôle J2-AM-01 conforme. Si écart, STOP et formateur.

## 1 — Sélectionner les Pods (S81, 4 min)
Reprendre le kubeconfig dédié exporté dans le terminal B ; si session nouvelle, reprendre l'export de J2-AM-01.
```bash
cd ~/cloudshop-lab/labs/day-01/exposure
bash guard.sh
```
Si le guard échoue, ne pas continuer. Prédire le nombre de résultats pour app=commandes et app=catalogue.
```bash
kubectl get pods -n cloudshop --show-labels
kubectl get pods -n cloudshop -l app=commandes
kubectl get pods -n cloudshop -l app=catalogue
```
-n = namespace ; --show-labels = afficher les étiquettes ; -l = filtrer par selector. Relever les nombres et noms réels. Choisir un Pod Commandes prêt de la liste, sans modifier ses labels. Si le nombre diffère de trois Commandes et un Catalogue ou si un Pod est non prêt, STOP.

## 2 — Inspecter un seul Pod (S82, 4 min)
Dans le même terminal :
```bash
read -r POD
```
Après cette commande, saisir le nom exact du Pod Commandes choisi et appuyer sur Entrée. La variable POD conserve ce texte dans le shell ; -r évite d'interpréter les backslashes. Ne pas saisir un nom illustratif.
```bash
kubectl get pod "$POD" -n cloudshop --show-labels
kubectl get pod "$POD" -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
```
Vérifier que le nom et le label app=commandes correspondent et que le Pod est prêt. Noter UID ; avant logs puis exec relire ce même UID (commande JSONPath ci-dessus), STOP si Pod remplacé, erreur ou label inattendu. Sinon STOP.
```bash
kubectl describe pod "$POD" -n cloudshop
```
Relever Node, Controlled By, Image, State, Ready, Restart Count, Conditions et un événement s'il existe. Expliquer une différence entre READY et STATUS. Ne pas relancer avec un nom ancien si le Pod a disparu.

## 3 — Lire des logs (S83, 4 min)
```bash
kubectl logs "$POD" -n cloudshop --tail=5
```
--tail=5 demande au plus les cinq dernières lignes. Les logs sont ceux du conteneur ; relever une ligne HTTP si disponible : component, instance, method, path, status et duration_ms. Si seulement startup, /health ou aucune ligne, noter ce que vous voyez. Ne pas inventer de requête métier ; ne pas provoquer de trafic supplémentaire pour remplir la fiche.

## 4 — Lire la version dans le conteneur (S84, 4 min)
```bash
kubectl exec "$POD" -n cloudshop -- cat /app/VERSION
```
-- sépare les options de kubectl de cat et son argument. La commande cat lit le fichier dans le conteneur ; exec ouvre un processus, ce n'est pas une lecture API get. Ne pas utiliser exec avec des commandes arbitraires. Noter la version effectivement affichée. Pas de shell interactif ni d'autre commande. Si erreur ou résultat inattendu, STOP, garder la sortie. Dans un Pod multi-conteneurs, -c NOM identifie le conteneur ; ici un seul conteneur, ne pas ajouter d'option inutile.

## 5 — Relier les labels au Service (S85, 4 min)
```bash
kubectl describe svc commandes -n cloudshop
kubectl get pods -n cloudshop -l app=commandes -o wide
kubectl get endpointslices -n cloudshop -l kubernetes.io/service-name=commandes
```
Comparer Selector et les IP des Pods aux destinations affichées. Pour lire les conditions ready/terminating, utiliser si nécessaire (avec le formateur) :
```bash
kubectl get endpointslices -n cloudshop -l kubernetes.io/service-name=commandes -o yaml
```
-o wide ajoute notamment IP et Node ; -o yaml affiche le document détaillé. Relever les noms, adresses, conditions des destinations ; ne pas confondre le label des EndpointSlices avec celui des Pods.
```bash
kubectl get deployments -n cloudshop
kubectl get svc -n cloudshop
```
Comparer à l'état initial, garder le cluster et les objets pour J2-AM-03.

## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Prédiction et résultats des deux selectors | |
| Nom réel du Pod choisi / label / nœud | |
| Contrôleur / image / état / Ready / restarts | |
| Événement réel ou absence | |
| Ligne de log observée et interprétation (sans donnée sensible) | |
| Version lue par exec / erreur éventuelle | |
| Selector Service / IP et conditions des endpoints | |
| État final et écarts | |
Questions : pourquoi deux Pods peuvent-ils avoir le même label ? Quelle différence entre get, describe, logs et exec ? Une correspondance de label garantit-elle une destination prête ? Un log /health suffit-il à prouver une commande ? Conserver les preuves réelles, ne pas effectuer de correction improvisée.
