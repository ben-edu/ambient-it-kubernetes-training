# J3-PM — dossier de conception (28/11/2026)
[DRAFT] Suite du [matin J3](J3_AM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 13:30. Recontrôler l'état réel après pause ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-PM-01 | 13:30–14:15 | [S207–S215](fluentd/STORYBOARD.md), brouillon |
| J3-PM-02 | 14:15–15:00 | [S216–S224](prometheus/STORYBOARD.md), brouillon |
| J3-PM-03 | 15:00–15:45 | [S225–S233](opentelemetry/STORYBOARD.md), brouillon |
| J3-PM-04 | 15:45–16:20 | À concevoir — Grafana |
| J3-PM-05 | 16:20–17:00 | À concevoir — Diagnostic / QCM |
[OPEN] Dernier bloc QCM/satisfaction : horaire officiel automatique 16h signalé antérieurement, conflit avec TIMETABLE 16:20–17:00 à résoudre avant validation finale ; ne pas modifier silencieusement le canon.
Entrée prévue : base J2 (CloudShop 1/3, services, Argo/GitOps R2, Fluentd existant 3 collectors/1 receiver scope cloudshop, tunnel fermé), J3-AM 3 Pods stockage test + 2 PostgreSQL Primary/Standby, 5 couples PVC/PV/7Gi demandés, 3 headless Services et quatre sessions réelles SESSION/VSESSION/SSESSION/DSESSION. Aucun nouvel outil de monitoring/tracing ajouté matin ; Metrics API possible. Ne pas réinstaller Fluentd, ni réutiliser manifeste historique incompatible, ni refaire baseline. Les preuves historiques ne sont pas un PASS du parcours classe. J1/J2/J3-AM conçus en brouillon, 1050/1260 min, 206 slides, 28 blocs. Répétition DaaS après confirmation snapshot/restauration selon HANDOFF. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-PM-01 conçu, voir état actif.]


[DRAFT 28/11/2026] [J3-PM-01 S207–S215](fluentd/STORYBOARD.md) conçu : 45 min, six ressources, réutilisation Fluentd J2, gate DB/J2 et plan cibles, config lue, 1–2 GET404 fictifs distincts, rapprochement source/receiver UTC/UID/JSON, verdict 2/1/0 nodes, conservation cinq sessions et cinq PVC/PV. Aucun PASS nouveau. J3-PM 45/210 min, total 1095/1260 (86.90 %, 430 T/665 P), 215 slides, 29 blocs. Contrôles locaux documentés ; format réel, durée et répétition ouverts. Aucun changement de VM.
[HISTORIQUE 28/11 — J3-PM-02 conçu, voir état actif.]

[DRAFT 28/11/2026] J3-PM-02 : 15 T/30 P, six ressources, Prometheus seul, 3 cibles, up/API/Argo et rate si disponible, TSDB emptyDir. Garder six sessions, cinq PVC/PV et tout état précédent, Grafana différé. J3-PM 90/210min, total 1140/1260 (90.48 %, 445 T/695 P), 224 slides, 30 blocs. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-PM-03 conçu, voir état actif.]

[DRAFT 28/11/2026] J3-PM-03 : 20 T/25 P, six ressources, cert-manager/Operator/Collector épinglés, deux spans client OTLP liés à GET santé réel, debug et filiation, verdict complet/partiel, aucun backend ni trace métier. Garder sept sessions, cinq PVC/PV, Prometheus actif et tout état précédent. J3-PM 135/210min, total 1185/1260 (94.05 %, 465 T/720 P), 233 slides, 31 blocs. Aucun PASS nouveau.

**NEXT unique : conception détaillée J3-PM-04 à partir de S234 (15:45–16:20, Grafana : dashboard basé sur de vraies métriques, 10 min théorie / 25 min TP prévues, J3-10 Visualisation unifiée Grafana) ; reprendre base J2/J3-AM, Fluentd, Prometheus actif avec séries et cert-manager/Operator/Collector conservés, cinq PVC/PV/7Gi demandés, SESSION/VSESSION/SSESSION/DSESSION/LSESSION/MSESSION/TSESSION réelles, preuves et verdicts logs/trace de test réels (complet/partiel), aucune nouvelle baseline ; relire ADV-05a API et vérification visuelle historique si disponible, labs/day-03/observability/metrics.yaml et prepare-metrics-env01.sh, smoke/cache et prom.py/prom.sh/otel.py/otel.sh ; séparer seulement trois objets Grafana historiques (ConfigMap provisioning/dashboards, Deployment, Service) image cache Never, namespace cloudshop-metrics existant, créer Secret admin aléatoire privé sans fuite Git/terminal partagé, aucune réapplication combinée ni remplacement Prometheus, conserver UID/échantillons ; adapter minimalement inventaire exact de prom.py pour accepter uniquement ressources Grafana identifiées et vérifiées via GSESSION, défaut strict sans Grafana conservé, maintenir réutilisation des gates OTel et précédents sans refaire baseline, tester régression ; vérifier datasource Prometheus et dashboard UID/trois panneaux avec vraies données via API, accès navigateur loopback temporaire et preuve visuelle réelle à obtenir en répétition, fermeture tunnel ; pas de backend logs/traces ni fausse visualisation unifiée, expliciter couverture partielle de J3-10 au-delà des métriques et limites, aucun faux screenshot ; garder tout état, aucun PASS nouveau sans preuve, aucune mutation VM pendant conception, snapshot Pascal en attente selon dernier état enregistré, conflit QCM/satisfaction16h vs TIMETABLE ouvert à résoudre avant validation finale, aucun cockpit avant fin J3.**
