# TP apprenant — Prometheus (S219–S224)
[DRAFT] 14:30–15:00, 30 min prévues. VM exclusive, terminal B, aucun secret réel. Pas de Grafana, OTel, nouvelle exposition ou réinstallation. Garder les cinq sessions existantes. STOP sur garde, collision, écart ou durée insuffisante ; aucune relance de création.
## 1 — Préparer (S219, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/prometheus
MSESSION=$(mktemp -d "$HOME/metrics.XXXXXX") && printf '%s\n' "$MSESSION"
```
STOP si échec ; vérifier les cinq sessions originales et kubeconfig dédié régulier non symlink. Puis :
```bash
export SESSION VSESSION SSESSION DSESSION LSESSION MSESSION
bash prom.sh prepare
```
MSESSION privée neuve ; ne pas recréer les autres. Le script relit les preuves J2, volumes/DB et Fluentd (verdict réel conservé), cache et capacité, absence de collisions. Relever HOST_CAPACITY, verdict précédent et PROM_PREPARED uniquement si vus. 
## 2 — Déclarer Prometheus (S220, 5 min)
```bash
cat prometheus.yaml
date -u +%FT%TZ
bash prom.sh create
kubectl get deploy,pods,svc -n cloudshop-metrics
```
Identifier SA, ClusterRole/Binding /metrics, ConfigMap jobs, Deployment, Service et Never. Prédire les trois cibles statiques : prometheus, kubernetes-api (HTTPS avec CA et SA dédié), argocd. Ni métriques métier CloudShop ni CPU/RAM des Pods ne sont collectées par ce manifeste. Confirmer CREER PROMETHEUS après accord du formateur. Create crée les objets séparément, refuse collision ; consigner UID. Ne jamais afficher token du SA, ne pas appliquer metrics.yaml historique.
## 3 — Vérifier (S221, 5 min)
```bash
bash prom.sh ready
date -u +%FT%TZ
kubectl get pods,svc -n cloudshop-metrics -o wide
kubectl get pvc -A
```
Noter PROM_READY, Pod/UID/Node/IP, Service et état réel. -n sélectionne namespace, -o wide détails, -A tous namespaces. Identifier emptyDir et rétention (6h, 512MB, emptyDir sizeLimit 1Gi) dans manifeste ; aucun nouveau PVC. La rétention n'est pas une sauvegarde et le seuil sizeLimit n'est pas une réservation.
## 4 — Interroger up (S222, 5 min)
```bash
bash prom.sh targets
date -u +%FT%TZ
```
Le script lance kubectl exec dans Catalogue, conteneur catalogue, Python client préparé vers Service interne prometheus.cloudshop-metrics.svc.cluster.local:9090/api/v1/query?query=up. Aucun appel de commande métier, aucun tunnel. Relever UP_SAMPLES, les valeurs et labels job/instance, heure ; expliquer 1, 0, absent. Ne pas recopier une valeur historique.
## 5 — Interroger deux métriques (S223, 5 min)
```bash
bash prom.sh samples
```
Le script interroge les expressions ci-dessous (PromQL, pas commandes shell) :
```promql
sum(apiserver_request_total)
argocd_app_info{name="cloudshop-gitops"}
sum(rate(apiserver_request_total[1m]))
```
sum additionne les séries, le filtre name sélectionne application, [1m] fenêtre de 1 minute pour rate (variation moyenne par seconde). Relever API_REQUESTS_TOTAL, ARGO_APP_METRIC, API_RATE_1M ; résultat rate vide = NON OBSERVÉ, pas 0. Le compteur peut être réinitialisé ; rate estime le débit moyen par seconde et gère les resets de compteur, pas le débit métier. Aucun benchmark ni mesure métier.
## 6 — Conserver (S224, 5 min)
```bash
bash prom.sh final
free -h
df -h /
```
Noter J3_PM02_METRICS_MATCH seulement si affiché. Garder Prometheus et ses échantillons, noter MSESSION, les six sessions et toutes ressources précédentes ; tunnel fermé.
| Observation | Valeur réellement constatée / statut |
|---|---|
| Garde, verdict Fluentd, marge, cache | |
| UID namespace et six objets, heure de création | |
| Pod, node, UID/IP, Service, PVC, heure Ready | |
| up : job/instance/valeur et heure pour chaque cible | |
| API_REQUESTS_TOTAL : valeur/heure/unité | |
| ARGO_APP_METRIC : labels/valeur/heure | |
| API_RATE_1M : valeur/unité ou absence | |
| Garde finale, RAM/disque/durée/écart | |
Pourquoi up=1 n'est-il pas preuve métier ? Pourquoi un compteur n'est-il pas un débit ? Les données sont-elles durables après suppression du Pod ? Garder les observations.
