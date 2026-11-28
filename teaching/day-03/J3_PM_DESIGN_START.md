# J3-PM — dossier de conception (28/11/2026)
[DRAFT] Suite du [matin J3](J3_AM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 13:30. Recontrôler l'état réel après pause ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-PM-01 | 13:30–14:15 | [S207–S215](fluentd/STORYBOARD.md), brouillon |
| J3-PM-02 | 14:15–15:00 | À concevoir — Prometheus |
| J3-PM-03 | 15:00–15:45 | À concevoir — OpenTelemetry Operator |
| J3-PM-04 | 15:45–16:20 | À concevoir — Grafana |
| J3-PM-05 | 16:20–17:00 | À concevoir — Diagnostic / QCM |
[OPEN] Dernier bloc QCM/satisfaction : horaire officiel automatique 16h signalé antérieurement, conflit avec TIMETABLE 16:20–17:00 à résoudre avant validation finale ; ne pas modifier silencieusement le canon.
Entrée prévue : base J2 (CloudShop 1/3, services, Argo/GitOps R2, Fluentd existant 3 collectors/1 receiver scope cloudshop, tunnel fermé), J3-AM 3 Pods stockage test + 2 PostgreSQL Primary/Standby, 5 couples PVC/PV/7Gi demandés, 3 headless Services et quatre sessions réelles SESSION/VSESSION/SSESSION/DSESSION. Aucun nouvel outil de monitoring/tracing ajouté matin ; Metrics API possible. Ne pas réinstaller Fluentd, ni réutiliser manifeste historique incompatible, ni refaire baseline. Les preuves historiques ne sont pas un PASS du parcours classe. J1/J2/J3-AM conçus en brouillon, 1050/1260 min, 206 slides, 28 blocs. Répétition DaaS après confirmation snapshot/restauration selon HANDOFF. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-PM-01 conçu, voir état actif.]


[DRAFT 28/11/2026] [J3-PM-01 S207–S215](fluentd/STORYBOARD.md) conçu : 45 min, six ressources, réutilisation Fluentd J2, gate DB/J2 et plan cibles, config lue, 1–2 GET404 fictifs distincts, rapprochement source/receiver UTC/UID/JSON, verdict 2/1/0 nodes, conservation cinq sessions et cinq PVC/PV. Aucun PASS nouveau. J3-PM 45/210 min, total 1095/1260 (86.90 %, 430 T/665 P), 215 slides, 29 blocs. Contrôles locaux documentés ; format réel, durée et répétition ouverts. Aucun changement de VM.
**NEXT unique : conception détaillée J3-PM-02 à partir de S216 (14:15–15:00, Prometheus : cibles et requêtes métriques, 15 min théorie / 30 min TP prévues, J3-08 Déployer collecte metrics Prometheus) ; reprendre état prévu J2/J3-AM et Fluentd J3-PM-01 conservés, cinq PVC/PV/7Gi demandés et SESSION/VSESSION/SSESSION/DSESSION/LSESSION réelles, verdict logs réel (complet/partiel/non observé) sans nouvelle baseline ; relire ADV-05a, labs/day-03/observability/metrics.yaml et prepare-metrics-env01.sh, smoke/cache DaaS et versions verrouillées ; séparer manifest historique combiné en ressources Prometheus seules (namespace cloudshop-metrics, RBAC minimal /metrics API, config, Deployment/Service), image cache Never, cibles self/API server/Argo CD, vérifier identité et endpoints, requêtes API up par job et échantillons apiserver_request_total/argocd_app_info, distinguer métriques observées des métriques métier ou conteneurs absentes, pas de fausse courbe ni de benchmark, accès loopback temporaire ou lecture interne, vérifier rétention/emptyDir et marge ; Grafana seulement J3-PM-04, OTel seulement J3-PM-03 ; préserver ressources et preuves, aucune mutation VM pendant conception, snapshot Pascal en attente selon dernier état enregistré, aucun cockpit avant fin J3.**
