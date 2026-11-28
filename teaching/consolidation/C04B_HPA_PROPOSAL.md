# C04b — HPA, proposition de démonstration isolée
[PROPOSAL / NOT TESTED] 28/11/2026. Objectif SRC-01 transversal explicite : passage à l'échelle automatique des applications. S64 reste scale manuel et notion HPA. Le manifeste labs/day-01/kubernetes/cloudshop-initial.yaml ne définit pas resources.requests.cpu. Une cible CPU en pourcentage exige les requests CPU et l'API metrics.k8s.io. Un Pod metrics-server visible n'est pas preuve de métriques disponibles. Sources : https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ ; https://v1-35.docs.kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/.
## Choix proposé
Charge synthétique séparée, namespace cloudshop-hpa-demo, image golden docker.io/library/cloudshop-commandes:1.0 déjà importée sur trois nodes, commande Python substituée (ne lance pas Commandes métier). Aucun nouveau registre, paquet, Service, port ou image. CPU request 100m, limit 200m, memory 32Mi/64Mi par Pod, min1/max3, cible 50%, stabilisation scaleDown 30s au lieu du défaut 300s (raccourci pédagogique, pas réglage prod). Le processus principal est inactif ; un exec borné de 120s produit la charge d'un Pod. 200m/100m = 200% de request possible sur celui-ci ; même à 3 Pods, moyenne théorique ~67%, pas mesure réelle. Total plafond CPU 600m et mémoire 192Mi pour ces trois Pods, hors composants système et coûts transitoires. Ce mécanisme montre une vraie boucle HPA si observée, pas trafic réel de la boutique. Pas de promesse de montée à 3 ni de retour à 1 en durée fixe. L'hypothèse peut échouer (metrics, délais, quota, scheduling, CPU disponible, throttling).
**Ne pas exécuter pendant C04b.** Manifeste candidat [hpa-demo.yaml](hpa-demo/hpa-demo.yaml) hors labs et hors ZIP C03 ; aucun état C03 modifié. À tester uniquement après snapshot/restauration confirmé, accord formateur, transfert du seul fichier expurgé à un dossier PREP dédié, révision figée, replay J1 conforme et avant J2 si créneau validé. Ne jamais modifier deployment/commandes, GitOps ni lock. Démo de 5–10 min proposée uniquement après mesure ; si impossible, conserver l'écart de couverture et arbitrer avec formateur/organisme. 
## PREP lecture seule (sur ENV03 autorisé, à venir)
Après confirmation que B utilise le kubeconfig existant et non symlink, reprendre la garde du TP. Ne pas afficher secrets. 
```bash
test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
  bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
STOP si le test ou le guard échoue. Seulement après succès :
```bash
kubectl get apiservice v1beta1.metrics.k8s.io
kubectl top nodes
kubectl top pods -n cloudshop
kubectl get hpa -A
kubectl get namespaces
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get svc -n cloudshop
kubectl get endpointslices -n cloudshop
```
STOP si garde échoue, metrics API indisponible, namespace candidat déjà présent, cluster/ressources non conformes ou HPA métier présent. Relever UID/états CloudShop avant (get objets -o jsonpath ciblé, pas credentials), mémoire/disque/CPU. Vérifier les trois références amd64 de l'image déjà importée ; ne pas pull/réimporter sans analyse. Test métier check-order.sh. Aucun changement de TLS metrics-server ni --kubelet-insecure-tls improvisé.
## Mutation candidate, uniquement après accord supplémentaire
Dans dossier contenant le YAML transféré, vérifier provenance/hash, créer uniquement si namespace absent : 
```bash
kubectl create -f hpa-demo.yaml
kubectl get namespace cloudshop-hpa-demo -o jsonpath='{.metadata.uid}{"\n"}'
kubectl get deploy,hpa,pods -n cloudshop-hpa-demo
kubectl rollout status deploy/hpa-cpu -n cloudshop-hpa-demo --timeout=90s
kubectl top pods -n cloudshop-hpa-demo
kubectl describe hpa hpa-cpu -n cloudshop-hpa-demo
```
Create refuse ressources homonymes mais peut créer partiellement ; si erreur ne pas relancer, conserver preuve et traiter ciblé. Relever UID namespace/deployment/hpa, nom et UID du Pod initial, conditions AbleToScale/ScalingActive et métrique numérique (pas unknown). Si HPA a déjà changé replicas hors charge, expliquer et attendre un état de référence 1 prêt. Aucun scale manuel pour provoquer un résultat.
Dans terminal B, relever le seul nom réel (substituer NOM_REEL, sans guillemets de remplacement) ; dans terminal A séparé avec même kubeconfig et garde validée, lancer une seule fois :
```bash
kubectl exec -n cloudshop-hpa-demo NOM_REEL -- python -c $'import time\nend=time.monotonic()+120\nwhile time.monotonic()<end:\n    pass'
```
Charge CPU monotonic limitée 120 secondes, cgroup plafonne à 200m ; interrompre la démonstration si pression ou erreur. Ne pas exécuter en boucle, ne pas dupliquer dans les nouveaux Pods, pas de workload CloudShop touché. Depuis B observer à intervalles de 15–30s (lecture, pas watch sans limite) : 
```bash
kubectl get hpa -n cloudshop-hpa-demo
kubectl describe hpa hpa-cpu -n cloudshop-hpa-demo
kubectl top pods -n cloudshop-hpa-demo
kubectl get deploy,pods -n cloudshop-hpa-demo
kubectl get events -n cloudshop-hpa-demo
```
Relever timestamps, currentMetrics, desiredReplicas, currentReplicas, événements SuccessfulRescale si présents, Pods Ready. Après fin de l'exec, confirmer fin de charge et mesurer baisse CPU puis retour vers 1 après stabilisation. Fenêtre max observation proposée 6 min depuis charge ; si pas de convergence, échec/partiel, ne pas prolonger indéfiniment, ne pas modifier seuils à l'aveugle. Critères séparés : 1 départ, métrique valide, HPA demande >1 sous charge et nouveau Pod Ready, HPA demande 1 après charge puis retour 1 Ready, CloudShop inchangé et métier OK. Un simple get hpa ou un scale manuel ne prouve rien.
## Retour contrôlé
Après observation et accord, refaire garde et comparer les UID des deux objets et du namespace avec les UID enregistrés ; confirmer absence d'autres workloads/objets utilisateur dans ce namespace dédié. Ne jamais supprimer un namespace non créé par cette démo. Si état/UID différent, STOP, intervention formateur ; snapshot fournisseur si retour incertain. D'abord supprimer seulement HPA puis Deployment par noms exacts (délais bornés), vérifier absence de Pods/objets démo, recenser ressources namespaced restantes (objets système attendus), puis supprimer le namespace uniquement si entièrement réservé, UID initial et accord explicite. Exemples après ces contrôles :
```bash
kubectl delete hpa hpa-cpu -n cloudshop-hpa-demo --timeout=90s
kubectl delete deploy hpa-cpu -n cloudshop-hpa-demo --timeout=90s
kubectl get pods,hpa,deploy -n cloudshop-hpa-demo
kubectl delete namespace cloudshop-hpa-demo --timeout=90s
```
Ne pas enchaîner aveuglément : STOP à chaque erreur ou présence inattendue, pas de --force. Vérifier namespace absent, aucun HPA métier, CloudShop 1/3, identités/Services/Ready, métier via check-order.sh, garde et ressources. Si UID CloudShop change sans mutation démo, analyser et ne pas prétendre état identique. Sauver les preuves expurgées hors VM. Aucun test serveur ni temps mesuré à C04b.
## Formulation orale proposée
« Le ReplicaSet maintient une consigne. Dans le scale manuel, je change cette consigne. Avec le HPA, une politique utilise des mesures de CPU, par exemple. Nous demandons de garder entre une et trois instances et de viser la moitié de la CPU demandée. Si les mesures montent, le contrôleur peut demander plus de réplicas. Quand la charge baisse, il peut les réduire après une attente. Dans notre démo, nous utilisons une charge artificielle séparée, pas des commandes réelles. Nous vérifierons les chiffres et les nouveaux Pods. » 
Question : « Si le CPU augmente mais que metrics-server ne fournit aucune mesure, peut-on conclure que HPA fonctionne ? » Attendu : non ; examiner métriques et conditions. Aucun déploiement HPA en CLASS avant validation/arbitrage.
