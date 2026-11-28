# TP apprenant — Validation formative du matin (S115–S119)
[DRAFT] 12:10–12:30. VM dédiée, terminal B, tunnel A fermé. Évaluation formative : lire, prévoir, vérifier et expliquer. Ne créer, modifier ou supprimer aucun objet Kubernetes. Une commande simulée non persistée est prévue ; aucune commande de vente réelle. En cas d'écart STOP, garder la sortie et demander aide. Ne pas consulter le corrigé avant restitution.

## 0 — Prédiction (S115, 4 min)
Le fichier initial de Commandes contient replicas: 1. Le cluster devrait maintenant avoir trois réplicas. Que risquerait une réapplication du fichier initial (qui contient une consigne différente) ? Comment vérifier consigne et état sans modifier le cluster ? Écrire une réponse avant la manipulation.

## 1 — Vérifier l'état de départ (S116, 3 min)
Si nouveau terminal, export KUBECONFIG="$HOME/.cloudshop-kubeconfig".
```bash
cd ~/cloudshop-lab/labs/day-02/validation
bash ../configuration/guard-start.sh
```
Si la garde échoue, STOP. Relever le snapshot et vérifier les objets temporaires des contrôleurs :
```bash
kubectl get job/lab-calcul rs/lab-workers ds/lab-agents -n cloudshop --ignore-not-found -o name
kubectl get pods,deployments,rs,ds,jobs,svc -n cloudshop -l training.cloudshop/controller -o name
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
```
--ignore-not-found évite une erreur pour un nom absent ; -o name affiche les noms seuls ; -l filtre le label. Les deux premières commandes doivent réussir sans afficher de nom. Relever les quatre Pods attendus, leurs nœuds/IP/états et les deux Services. Comparer au snapshot de fin J2-AM-05. Si objet temporaire ou Pod supplémentaire, ou écart de disponibilité, STOP ; ne pas supprimer.

## 2 — Lire YAML, consigne et destinations (S117, 4 min)
```bash
cat ../../day-01/kubernetes/cloudshop-initial.yaml
kubectl get deploy commandes -n cloudshop -o jsonpath='{.spec.replicas}{"\n"}{.status.readyReplicas}{"\n"}'
kubectl describe svc commandes -n cloudshop
kubectl get pods -n cloudshop -l app=commandes -o wide
kubectl get endpointslices -n cloudshop -l kubernetes.io/service-name=commandes -o yaml
```
JSONPath sélectionne ici les deux champs spec.replicas (consigne) et status.readyReplicas (état). Relever la valeur du fichier et les deux valeurs actuelles ; comparer le selector, la ClusterIP et les IP des Pods avec les destinations ready, non terminating. Un EndpointSlice peut contenir plusieurs destinations. Expliquer le rôle de chaque élément.
Question orale, **ne pas exécuter** : quelle commande permettrait de demander quatre réplicas de Commandes, et pourquoi choisir cet objet plutôt qu'un ReplicaSet géré ?

## 3 — Vérifier une commande simulée (S118, 4 min)
```bash
bash ../configuration/show-message.sh
bash ../../day-01/deploy/check-order.sh
```
Le premier script lit /info dans Catalogue et relève version, instance et message ; le second teste le DNS interne et le scénario métier simulé. Noter résultats réels : message, version, DNS_COMMANDES, PRODUCTS, HTTP, total_cents, order_version, order_instance. Comparer DNS et instance aux relevés précédents. Si erreur ou résultat incohérent, STOP. Pas de test navigateur, pas de relance manuelle aveugle. Une commande nominale ne prouve pas une disponibilité continue.

## 4 — Restitution (S119, 5 min)
Expliquer le risque du fichier initial, la différence ClusterIP/Headless, la modification ConfigMap A→B dans une variable d'environnement, base64, Job/RS/DS. Le formateur corrige après les réponses. Relever une notion à consolider. Garder les ressources du cluster et les fichiers, tunnel fermé. Reprise 13:30, contrôle réel avant prochaine mutation. Émargement Digiforma envoyé à 13h, reprise à 13:30 ; ne pas compter l'administration comme TP. Aucun import des images caché pendant pause.

## Fiche d'observation (à remplir)
| Observation | Valeur constatée / explication |
|---|---|
| Prédiction sur YAML initial | |
| Garde / noms et labels temporaires / snapshot | |
| Fichier replicas / spec / readyReplicas | |
| Service selector / ClusterIP / IP et conditions endpoints | |
| Commande de scale proposée oralement | |
| Message / version / DNS / instance | |
| HTTP / total / version / order_instance | |
| Comparaison état fin précédent / écart / temps | |
| Une notion à revoir | |
Aucune valeur attendue ne doit être recopiée comme observation réelle. En l'absence de preuve, noter non observé.
