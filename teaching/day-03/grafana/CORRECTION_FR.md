# Correction privée — J3-PM-04
[DRAFT] Attendus, pas constatés dans le parcours séparé actuel.
- S234 : navigateur→Grafana→datasource proxy→Prometheus. Prometheus collecte/stocke ; Grafana interroge et présente. Aucun backend logs/traces interrogeable, couverture J3-10 partielle.
- S235 : trois panneaux up (scrape), sum(rate(apiserver_request_total[1m])) (requêtes API Kubernetes/s), argocd_app_info{name="cloudshop-gitops"} (labels). Fenêtre graphique 15min, calcul rate 1m, refresh10s. No data ≠ zéro ; état GitOps ≠ succès métier.
| Phase | Attendu / preuve |
|---|---|
| S236 | sept sessions et état cumulatif conformes, GSESSION privée, cache ID/architecture hôte/tag nodes, 4 noms absents, port13000 libre, marge provisoire, GRAFANA_PREPARED |
| S237 | Secret UID seul, CM/Deployment/Service UID, Never, namespace et Prometheus conservés ; password aléatoire non affiché |
| S238 | GRAFANA_READY : Pod/owner/endpoint et configuration ; GRAFANA_API_EVIDENCE health, datasource UID cloudshop-prometheus proxy/URL, dashboard UID cloudshop-overview, 3 IDs/types/expr, up trois exacts 1, total API positif, Argo Synced Healthy, rate réel fini ≥0 ou RATE_NOT_OBSERVED |
| S239 | observation réelle et distincte de l'API, fenêtre/heure/valeurs/labels et unités, capture expurgée vérifiée manuellement ; déclaration VU/PARTIEL/NON OBSERVE, tunnel fermé, aucun credential |
| S240 | extension contrôlée GSESSION et état initial Prometheus inchangé, relecture gates/metrics et Grafana API, J3_PM04_RETAINED, déclaration navigateur séparée, marge ; préserver tout |
## Diagnostic
| Écart | Conduite sans mutation |
|---|---|
| Port occupé / collision / garde | STOP, relever ss -lntH 'sport = :13000', noms/UID et contrôle précédent ; ne pas tuer de processus tiers, ni supprimer namespace/Secret |
| Pending/CrashLoop | kubectl get pods -n cloudshop-metrics -o wide ; describe pod NOM_REEL ; events ciblés, cache/montage/permissions/ressources ; logs en privé avec redaction, aucun dump Secret |
| Endpoint absent | kubectl get svc,endpointslices -n cloudshop-metrics ; vérifier selectors, Ready, port, UID |
| API auth ou provisioning KO | Vérifier Secret UID (pas data), état Pod, CM grafana-provisioning, config et dashboard ; diagnostic privé, ne pas reset password ni désactiver auth ou modifier CM |
| Datasource/No data | vérifier Prometheus et sa config/3 cibles, URL interne, labels/expr, plage temporelle, rate fenêtre et échantillons ; ne pas inventer données |
| Navigateur indisponible | API preuve séparée, NON OBSERVE ; vérifier accès DaaS/tunnel SSH en PREP, aucune exposition publique |
| Contrôle final KO | STOP et préserver sessions/objets ; ne pas changer GRAFANA_INCLUDED, UID ou baseline pour contourner |
ADV05a historique : API dashboard et datasource up validés, navigateur non prouvé. Smoke DaaS /api/health valide combiné. Ces données ne sont pas un nouveau PASS. Si temps dépassé, statut partiel ; relire preuves existantes avec étiquette historique et reprendre sur décision explicite.

[C04d] 3 panneaux = 1 datasource Prometheus, pas trois signaux ; J3-10 reste PARTIAL même si API et navigateur conformes. Les résultats Fluentd/OTel relus séparément ne sont pas des datasources Grafana. [Extension](../../consolidation/C04D_GRAFANA_EXTENSION.md) non exécutée, pas de nouvelles images, aucun changement strict prom.py/graf.py. STOP mktemp ; si écran/enregistrement non privé, NON OBSERVE, aucune lecture password. Déclaration navigateur ne vaut pas capture vérifiée. Aucune baseline recréée.
