# TP apprenant — Services Kubernetes (S100–S105)
[DRAFT] 10:55–11:25, VM dédiée uniquement. Terminal B dans ~/cloudshop-lab/labs/day-02/services, A pour tunnel. Prérequis : sortie conforme J2-AM-03, kubeconfig dédié, aucune collision. Le formateur doit confirmer l'isolation réseau avant toute création NodePort (absence de route/accès non autorisé aux nœuds et port). Une IP privée et l'absence de publication Docker ne suffisent pas. Aucun changement réseau/pare-feu, aucune publication Internet. En cas d'écart STOP, garder preuves, demander aide.
## 1 — Vérifier ClusterIP (S100, 5 min)
Si nouvelle session, export KUBECONFIG="$HOME/.cloudshop-kubeconfig" dans chaque terminal utilisé.
```bash
cd ~/cloudshop-lab/labs/day-02/services
bash guard-start.sh
kubectl get svc -n cloudshop
bash ../../day-01/deploy/check-order.sh
```
Le garde lit l'état initial et vérifie noms/port, IP du nœud et réseau Docker local ; il ne valide pas toute l'isolation. Noter le snapshot et le résultat métier réel. Attendu : 1 Catalogue/3 Commandes, 2 Services ClusterIP, HTTP200 5000 centimes version 1.0. Dans A (même dossier, kubeconfig dédié) :
```bash
bash ../../day-01/exposure/open-shop.sh
```
Dans navigateur Ubuntu de la VM : http://127.0.0.1:18083/ ; deux claviers, Commander. Noter montant et instance. Garder A ouvert si fonctionnel. UI distincte du test interne. Le tunnel ne prouve pas la répartition de trafic.
## 2 — Créer NodePort (S101, 5 min)
Seulement après validation explicite par le formateur de l'isolation réseau et garde OK. Sinon parcours de secours : lire nodeport.yaml et headless.yaml sans les appliquer ; noter NodePort et Headless NON RÉALISÉS, sauter S102 et toute création/probe/cleanup. Garder S104 lecture seule et S105 fermer A + contrôle final. Dans B :
```bash
cat nodeport.yaml
kubectl create -f nodeport.yaml
kubectl get svc -n cloudshop
kubectl get svc catalogue-nodeport -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
```
-f indique fichier ; create refuse un nom existant. Relever le vrai UID au moment de la création. Type, ClusterIP, selector, port, targetPort, nodePort ; prédire le port utilisé par client VM. Vérifier deux Services initiaux toujours présents. Si erreur, STOP ; ne pas remplacer un objet existant.
## 3 — Tester NodePort (S102, 5 min)
Uniquement après création autorisée et UID relevé. Sinon analyser le trajet sur le schéma et ne pas lancer probe.sh.
```bash
bash probe.sh nodeport
```
Le script contrôle le Service, retrouve et vérifie l'IP privée agent-0 sur bridge Docker dédié, vérifie publications locales, lance GET /info depuis la VM sans proxy HTTP. Relever adresse/port, HTTP, UID, version, instance. Si erreur, STOP ; ne pas publier de port, modifier routes ou réessayer la création. Ce n'est pas un test externe.
## 4 — Headless (S103, 5 min)
Seulement si parcours mutation toujours autorisé et étape précédente conforme. Sinon lire le YAML, prédire les IP DNS, noter NON RÉALISÉ ; ne pas créer Headless séparément car le cleanup nominal exige les deux objets.
```bash
cat headless.yaml
kubectl create -f headless.yaml
kubectl get svc -n cloudshop
kubectl get svc commandes-headless -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}'
bash probe.sh headless
```
Relever UID, ClusterIP, prédiction du nombre d'IP DNS et résultats réels. Le script exécute la résolution DNS depuis Catalogue et GET /health et /info directs sur les trois IP attendues. Relever chaque réponse et version/instance vérifiées. Attendre la fin de la commande sans erreur ; marqueur interne seul insuffisant. La sortie ne mesure pas une répartition équilibrée. 
## 5 — Observer LoadBalancer (S104, 5 min)
```bash
kubectl get svc -n kube-system
kubectl get ds -n kube-system
kubectl get pods -n kube-system
```
Si le Service traefik existe :
```bash
kubectl describe svc traefik -n kube-system
```
Relever type/ports/ClusterIP/EXTERNAL-IP ou pending et noms svclb si présents. Aucune modification ni requête vers ses ports. Si absent, noter absence, discuter avec formateur. Ne pas créer un LoadBalancer.
## 6 — Nettoyage ciblé (S105, 5 min)
Ctrl+C dans A si tunnel actif. Uniquement si les deux Services ont été créés par ce TP et identifiés, et avec accord du formateur :
```bash
bash cleanup.sh
```
Saisir chaque UID noté lors de la création quand demandé, puis la phrase exacte SUPPRIMER SERVICES TP. Le script vérifie nom, label, spec et UID, recontrôle avant chaque suppression normale, supprime seulement les deux Services du TP, puis vérifie l'état initial et l'ordre interne. Si arrêt intermédiaire, ne pas relancer. Si un seul Service a été créé, ne pas lancer cleanup.sh ; appeler le formateur pour retour ciblé par UID. Si aucun créé (parcours lecture seule), ne pas lancer cleanup.sh ; contrôler la garde initiale et l'ordre interne avec les commandes ci-dessous après fermeture du tunnel.
```bash
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
```
Dans parcours lecture seule sans création, relancer uniquement le guard-start.sh et check-order.sh après fermeture A, noter preuve de retour et non-réalisation NodePort/Headless. Comparer snapshot initial/final (Pods, identités, IP, Services). Garder cluster, conteneurs Docker AM, deux Services initiaux et 1/3 réplicas. Aucun reset. Si non conforme, STOP avant TP suivant.
## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Snapshot initial et ordre HTTP/total/version/instance | |
| UI / montant / instance ou erreur | |
| Validation isolation par formateur (oui/non, preuve référencée) | |
| NodePort : UID/type/port/targetPort/nodePort/IP testée | |
| HTTP NodePort / version / instance ou erreur | |
| Headless UID/ClusterIP et ensemble des IP DNS/Pods | |
| 6 GET directs / marqueur / fin script | |
| LoadBalancer existant : type, IP/status, ports, svclb ou absent | |
| Nettoyage, snapshot final, ordre interne, écarts et temps | |
Questions : pourquoi conserver le Service commandes ClusterIP ? Quelle différence NodePort/port-forward ? Une IP privée prouve-t-elle l'isolation ? Headless fournit-il une VIP ? EXTERNAL-IP prouve-t-il un accès Internet ? 
