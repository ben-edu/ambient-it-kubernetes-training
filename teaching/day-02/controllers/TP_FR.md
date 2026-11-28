# TP apprenant — Jobs et contrôleurs (S110–S114)
[DRAFT] 11:45–12:10. VM dédiée, terminal B, tunnel A fermé. Objectif : créer trois charges distinctes par YAML, constater leurs comportements et les retirer sans modifier CloudShop. Noms autorisés : Job lab-calcul, ReplicaSet lab-workers, DaemonSet lab-agents. Aucun Service, aucune mutation de nœud, aucun changement des Deployments CloudShop. Après chaque commande, vérifier résultat ; STOP si erreur et appeler le formateur. Ne pas relancer une mutation à l'aveugle.
## 1 — Calcul fini (S110, 5 min)
Si nouveau terminal, export KUBECONFIG="$HOME/.cloudshop-kubeconfig".
```bash
cd ~/cloudshop-lab/labs/day-02/controllers
bash check.sh start
cat job.yaml
```
Le garde vérifie destination, état initial CloudShop, absence des objets/noms/labels du TP, trois nœuds Ready Linux sans taint bloquant et non cordonnés (condition volontairement stricte du lab). Noter snapshot de départ. Si garde KO, ne rien créer. Lire apiVersion, kind, metadata, spec, template, completions, parallelism, backoffLimit, activeDeadlineSeconds et restartPolicy. Prédire la fin du Pod.
```bash
kubectl create -f job.yaml
kubectl get job lab-calcul -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
kubectl wait --for=condition=complete job/lab-calcul -n cloudshop --timeout=70s
kubectl get job lab-calcul -n cloudshop
kubectl get pods -n cloudshop -l training.cloudshop/controller=batch
bash check.sh job
```
Create refuse un nom déjà présent ; -f indique un fichier. Relever UID au moment de la création, Complete, nom/phase du Pod et résultat du calcul. Ce calcul fini de taille limitée démontre un mécanisme batch, pas un benchmark intensif ni exactement-once. Wait attend la condition avec un délai borné. Le script vérifie le propriétaire, le code de sortie zéro et le résultat. En cas de timeout/Failed, STOP, garder sorties, ne pas recréer. Pourquoi READY 0/1 peut-il être normal ?
## 2 — ReplicaSet autonome (S111, 5 min)
```bash
cat replicaset.yaml
kubectl create -f replicaset.yaml
kubectl get rs lab-workers -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
kubectl wait --for=jsonpath='{.status.readyReplicas}'=1 rs/lab-workers -n cloudshop --timeout=60s
kubectl get pods -n cloudshop -l training.cloudshop/controller=replica -o wide
bash check.sh rs1
```
Comparer matchLabels et template.metadata.labels ; replicas vaut 1. Rs abrège ReplicaSet ; jsonpath sélectionne un champ ; wait attend ici le compteur Ready. -l filtre les labels ; -o wide affiche notamment NODE. Noter UID, vrai nom du Pod et nœud. Les workers de test restent actifs ; ils ne fournissent pas un Service. Ne pas viser un ReplicaSet appartenant à CloudShop.
## 3 — Réplicas (S112, 5 min)
Prédire le nombre de Pods après convergence et leur placement possible. Seulement après rs1 conforme, relire UID de lab-workers avec la commande de l'étape 2, le comparer à celui de création ; STOP si différent. Avec la cible exacte lab-workers :
```bash
kubectl scale rs/lab-workers -n cloudshop --current-replicas=1 --replicas=3
kubectl wait --for=jsonpath='{.status.readyReplicas}'=3 rs/lab-workers -n cloudshop --timeout=60s
kubectl get rs lab-workers -n cloudshop
kubectl get pods -n cloudshop -l training.cloudshop/controller=replica -o wide
bash check.sh rs3
```
--current-replicas=1 impose la consigne initiale ; --replicas=3 fixe la nouvelle. Relire le UID RS enregistré avant cette commande (STOP si différent). Scale modifie la consigne du seul RS de test. Comparer UID, nombre de Pods prêts et noms/nœuds avec l'étape précédente. Aucune répartition sur trois nœuds n'est imposée. Si non conforme, STOP.
## 4 — DaemonSet (S113, 5 min)
```bash
cat daemonset.yaml
kubectl create -f daemonset.yaml
kubectl get ds lab-agents -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
kubectl rollout status ds/lab-agents -n cloudshop --timeout=90s
kubectl get ds lab-agents -n cloudshop
kubectl get pods -n cloudshop -l training.cloudshop/controller=daemon -o wide
bash check.sh ds
```
Ds abrège DaemonSet. Lire nodeSelector, selector et fieldRef spec.nodeName (nom du nœud injecté dans NODE_NAME). Relever UID, desired/current/ready et les nœuds réels. Le script vérifie la présence d'un Pod prêt sur chacun des trois nœuds attendus, son propriétaire et son log AGENT_NODE. Si un nœud ne correspond pas, STOP ; ne modifier ni taint ni label, ne pas installer de collecteur.
## 5 — Retour à CloudShop (S114, 5 min)
Uniquement après création identifiée des trois objets par ce TP et accord oral du formateur :
```bash
bash check.sh cleanup
```
Saisir les UID notés lors de chaque création et la phrase SUPPRIMER CONTROLEURS TP. Le script recontrôle et supprime seulement les trois contrôleurs de test et leurs dépendants (foreground), puis vérifie absence des objets du TP, structure CloudShop et ordre interne. En cas d'arrêt ou création partielle, ne pas lancer/relancer le nettoyage nominal ; appeler le formateur. Aucune suppression de namespace ou de Deployment.
```bash
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
```
Comparer snapshots initial/final, noms et UID, IP et redémarrages des Pods et Services, ordre simulé. Garder le cluster et deux Services initiaux pour validation du matin. En cas d'écart, STOP avant toute mutation suivante.
## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Snapshot initial / garde / nœuds | |
| Job : UID, condition, Pod et résultat, durée | |
| RS initial : UID, nombre, nom/nœud | |
| RS après scale : UID, nombre, noms/nœuds | |
| DS : UID, desired/current/ready, noms/nœuds/logs | |
| Retrait des objets et snapshot final | |
| Ordre interne HTTP/total/version/instance, temps/écarts | |
Questions : quel contrôleur pour une API durable, un calcul fini, un agent par nœud ? Pourquoi ne pas scaler directement un RS géré par un Deployment ? Quelle différence entre 3 réplicas et un DaemonSet sur 3 nœuds éligibles ? La condition Complete garantit-elle qu'un programme ne s'est exécuté qu'une fois ? 
