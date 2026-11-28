# Correction privée — J3-PM-02
[DRAFT] Attendus, pas constatés dans le nouveau parcours.
- S216 pull /metrics chaque15s, timeout10s, TSDB, trois cibles statiques self/API/Argo, pas metrics métier/conteneur.
- S217 série nom+labels, up=1 dernier scrape représenté réussi, 0 échec, absent ≠ zéro ; pas preuve simultanée ni métier.
- S218 counter cumul/reset, sum total courant, rate par seconde sur fenêtre et plusieurs échantillons puis sum ; gauge argocd_app_info avec labels, pas rate.
| Phase | Critères attendus |
|---|---|
| S219 | cinq sessions réelles, état DB/J2/Fluentd (verdict précédent exact), MSESSION privée neuve, NS/ClusterRole/Binding absents, cache ID/amd64 hôte et tag/amd64 stores, RAM≥3GiB avant création et ≥8GiB disque / et DockerRootDir (provisoires), PROM_PREPARED |
| S220 | manifeste exact six objets historiques hors Grafana et Never, rôle dédié GET /metrics, CA/token SA, UID journal après accord ; aucun secret affiché |
| S221 | PROM_READY : Deployment1/Pod Ready owner RS, UID et endpoint, ClusterIP9090, config et RBAC conformes, emptyDir1Gi/6h/512MB, aucun PVC métriques |
| S222 | UP_SAMPLES : prometheus/127.0.0.1:9090, kubernetes-api/kubernetes.default.svc:443, argocd/argocd-metrics.argocd.svc.cluster.local:8082, exactement 3 valeurs 1 ; valeurs et timestamp d'évaluation réels |
| S223 | compteur sum positif unique, argocd_app_info name cloudshop-gitops unique, job/instance attendus, Synced/Healthy et valeur1 ; rate vecteur vide accepté, sinon req/s réel, erreur API STOP |
| S224 | final relecture précédente + identités/3 up et échantillons API/Argo + marge, J3_PM02_METRICS_MATCH ; préserver état |
## Diagnostic
| Écart | Conduite ciblée, sans mutation |
|---|---|
| Garde/collision/cache | STOP, noter état, inspecter namespace/rôle/binding existant et lock/store avec formateur, aucune suppression ou pull automatique |
| Pending/CrashLoop/Ready | kubectl get pods -n cloudshop-metrics -o wide ; kubectl describe pod NOM_REEL -n cloudshop-metrics ; kubectl get events -n cloudshop-metrics ; vérifier cache, montage, permission, config et ressources, logs ciblés en privé avec redaction si besoin |
| Endpoint absent | kubectl get svc,endpointslices -n cloudshop-metrics ; comparer Pod Ready, selectors, port et UID ; ne pas patch |
| Scrape API échoue | examiner CM prometheus-config, service kubernetes, SA/ClusterRole/Binding et CA/token montés sans afficher leur contenu, pas cluster-admin ni insecure_skip_verify |
| Argo absent | kubectl get svc argocd-metrics -n argocd ; état app GitOps ; job/instance/port, pas changement Argo aveugle |
| Vecteur vide / erreur | distinguer cible absente, pas assez d'échantillons pour rate, labels et erreur API, noter valeurs et timing ; pas de chiffre inventé |
| Temps dépassé | STOP, conserver preuves et objets, statut partiel, lecture preuves historiques séparée |
ADV-05a ENV01 historique : apply+rollout combined 210.040s, trois jobs UP, total211662, Argo Synced Healthy, Grafana datasource query valide ; ne pas copier ces résultats. Smoke DaaS précédent combined a aussi validé 3 UP. Aucun benchmark ni test de rétention. Pas de nettoyage nominal ; retour et corrections sur décision séparée. 

[C04d] MSESSION réussie et originale, aucun faux échantillon. Cibles statiques exactes, pas CPU/RAM Pods ni métriques métier ; up ≠ santé métier. API HTTPS CA/token SA dédié, aucun affichage token. 6h/512MB, emptyDir 1Gi non durables au remplacement. rate peut être vide ; ne pas confondre avec zéro. Seuil avant 3GiB RAM/8GiB disque, final via db.capacity 2GiB/8GiB, non sizing.
