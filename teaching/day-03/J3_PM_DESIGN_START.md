# J3-PM — dossier de conception (28/11/2026)
[DRAFT] Suite du [matin J3](J3_AM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 13:30. Recontrôler l'état réel après pause ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-PM-01 | 13:30–14:15 | [S207–S215](fluentd/STORYBOARD.md), brouillon |
| J3-PM-02 | 14:15–15:00 | [S216–S224](prometheus/STORYBOARD.md), brouillon |
| J3-PM-03 | 15:00–15:45 | À concevoir — OpenTelemetry Operator |
| J3-PM-04 | 15:45–16:20 | À concevoir — Grafana |
| J3-PM-05 | 16:20–17:00 | À concevoir — Diagnostic / QCM |
[OPEN] Dernier bloc QCM/satisfaction : horaire officiel automatique 16h signalé antérieurement, conflit avec TIMETABLE 16:20–17:00 à résoudre avant validation finale ; ne pas modifier silencieusement le canon.
Entrée prévue : base J2 (CloudShop 1/3, services, Argo/GitOps R2, Fluentd existant 3 collectors/1 receiver scope cloudshop, tunnel fermé), J3-AM 3 Pods stockage test + 2 PostgreSQL Primary/Standby, 5 couples PVC/PV/7Gi demandés, 3 headless Services et quatre sessions réelles SESSION/VSESSION/SSESSION/DSESSION. Aucun nouvel outil de monitoring/tracing ajouté matin ; Metrics API possible. Ne pas réinstaller Fluentd, ni réutiliser manifeste historique incompatible, ni refaire baseline. Les preuves historiques ne sont pas un PASS du parcours classe. J1/J2/J3-AM conçus en brouillon, 1050/1260 min, 206 slides, 28 blocs. Répétition DaaS après confirmation snapshot/restauration selon HANDOFF. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-PM-01 conçu, voir état actif.]


[DRAFT 28/11/2026] [J3-PM-01 S207–S215](fluentd/STORYBOARD.md) conçu : 45 min, six ressources, réutilisation Fluentd J2, gate DB/J2 et plan cibles, config lue, 1–2 GET404 fictifs distincts, rapprochement source/receiver UTC/UID/JSON, verdict 2/1/0 nodes, conservation cinq sessions et cinq PVC/PV. Aucun PASS nouveau. J3-PM 45/210 min, total 1095/1260 (86.90 %, 430 T/665 P), 215 slides, 29 blocs. Contrôles locaux documentés ; format réel, durée et répétition ouverts. Aucun changement de VM.
[HISTORIQUE 28/11 — J3-PM-02 conçu, voir état actif.]

[DRAFT 28/11/2026] J3-PM-02 : 15 T/30 P, six ressources, Prometheus seul, 3 cibles, up/API/Argo et rate si disponible, TSDB emptyDir. Garder six sessions, cinq PVC/PV et tout état précédent, Grafana différé. J3-PM 90/210min, total 1140/1260 (90.48 %, 445 T/695 P), 224 slides, 30 blocs. Aucun PASS nouveau.

**NEXT unique : conception détaillée J3-PM-03 à partir de S225 (15:00–15:45, OpenTelemetry Operator : déploiement et observation, 20 min théorie / 25 min TP prévues, J3-09 Déployer corrélation traces OpenTelemetry Operator) ; reprendre état J2/J3-AM, Fluentd et Prometheus seul conservés, cinq PVC/PV/7Gi demandés et SESSION/VSESSION/SSESSION/DSESSION/LSESSION/MSESSION réelles, verdict logs et preuves up/API/Argo si constatées, prom.sh final réutilisable tant que Grafana absent, aucune nouvelle baseline ; relire ADV-06 et preuves exactes, manifests cache cert-manager v1.21.3 et OpenTelemetry Operator v0.162.0 (SHA256 vérifiés), labs/day-03/observability/otel-collector.yaml, scripts historiques et smoke/cache DaaS ; concevoir installation séquencée cert-manager/Operator/CR Collector avec images cache Never (vérifier conteneurs générés et politique image selon CRD), certificats/webhook prêts et dry-run server si pertinent, ownership et endpoints, marge et temps, aucune réapplication aveugle ; distinguer déploiement opérationnel, instrumentation/propagation de contexte et réception/export de traces, concevoir preuve OTLP réelle et bornée avec spans corrélés trace_id et parent_span_id si faisable sans modifier CloudShop ni ajouter outil non justifié, signal synthétique explicitement identifié comme test et pas trace métier, vérifier réception/export debug réel et noter PARTIEL si preuve impossible ; aucun backend de stockage/traces ni Grafana anticipés, préserver Prometheus et tous objets, aucun fake screenshot ni PASS, aucune mutation VM pendant conception, snapshot Pascal en attente selon dernier état enregistré, aucun cockpit avant fin J3.**
