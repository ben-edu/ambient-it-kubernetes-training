# J3-AM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-PM](../day-02/J2_PM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 09:00. Recontrôler état réel ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-AM-01 | 09:00–09:15 | [S163–S165](storage-intro/STORYBOARD.md), brouillon |
| J3-AM-02 | 09:15–10:05 | [S166–S175](volumes/STORYBOARD.md), brouillon |
| J3-AM-03 | 10:05–10:45 | [S176–S183](stateful/STORYBOARD.md), brouillon |
| J3-AM-04 | 10:45–11:50 | [S184–S196](postgresql/STORYBOARD.md), brouillon |
| J3-AM-05 | 11:50–12:30 | À concevoir — Observabilité |
J3-AM-01 : 10 T/5 P prévues, six ressources, rappel et inventaire lecture seule, état J2 et session conservée, local-path default/WaitForFirstConsumer/Delete, absence PV/PVC et namespaces stockage/DB, provisioner convergé. Aucun PASS nouveau. J3-AM 15/210 min, total 855/1260 min conçues. État de sortie prévu identique J2, aucune création stockage, preuves conservées, tunnel fermé.

[HISTORIQUE 28/11 — J3-AM-02 conçu, voir état actif.]

J3-AM-02 : 15 T/35 P prévues, six ressources, expérience PVC vs emptyDir séparée du StatefulSet, PVC Pending puis Bound, UID avant/après, même PVC/PV/node et marqueur, aucune réécriture ni cleanup. J3-AM 65/210 min, total 905/1260 min conçues (71.83 %, 356 T/549 P). Conserver cloudshop-volumes/Deployment/Pod/PVC/PV et VSESSION ; adapter inventaire J3-AM-03, namespace distinct. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-AM-03 conçu, voir état actif.]

J3-AM-03 : 15 T/25 P prévues, six ressources, StatefulSet 2 replicas, headless, PVC/PV par ordinal, marqueurs distincts et DNS/HTTP croisés, remplacement ciblé, comparaison nom/UID/stockage et fichiers. Garder 3 PVC/PV/3 Pods stockage, sessions et base J2 ; inventaire exact adapté, pas réplication/HA prouvée. J3-AM 105/210 min, total 945/1260 min conçues (75 %, 371 T/574 P). Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-AM-04 conçu, voir état actif.]

J3-AM-04 : 20 T/45 P prévues, six ressources, Primary/Standby PostgreSQL17.12, deux PV/agents distincts, pg_basebackup, preuve streaming async et marqueur post-bootstrap écrit Primary lu Standby. Conserver 5 PVC/PV/7Gi demandés, 5 Pods stockage/DB et quatre sessions avec base J2. J3-AM 170/210 min, total 1010/1260 min conçues (80.16 %, 391 T/619 P). Aucun PASS nouveau.

**NEXT unique : conception détaillée J3-AM-05 à partir de S197 (11:50–12:30, observabilité : concepts OpenTelemetry, logs/métriques/traces, stratégie cloud native, 24 min théorie / 16 min TP prévues, J3-04/05/06 ; relire libellés exacts TIMETABLE et syllabus) ; reprendre base J2 intacte, cloudshop-volumes 1 Pod/PVC/PV 1Gi, cloudshop-storage 2 Pods/2 PVC/PV 1Gi et Service headless, cloudshop-db Primary/Standby PostgreSQL 17.12 sur agents distincts, 2 PVC/PV 2Gi et 2 Services headless, streaming async et marqueur si preuve réelle, 5 couples PVC/PV/7Gi demandés et SESSION/VSESSION/SSESSION/DSESSION conservées ; concevoir distinction monitoring/observabilité, rôle logs/métriques/traces, corrélation à partir de CloudShop et état réel lecture seule, introduction OpenTelemetry (instrumentation/SDK, Collector, backend et Operator distingués), collecte/traitement/export et stratégie Cloud Native ; exploiter signaux déjà disponibles et noter limites (Fluentd J2 scope cloudshop, aucune trace instrumentée ni Prometheus/Grafana/OTel installés en classe à ce stade), ne pas simuler de vraies traces ou installer nouveaux outils avant J3-PM ; prévoir transition vers Fluentd/Prometheus/OpenTelemetry/Grafana, reprendre inventaire et preuves sans nouvelle baseline ni effacement, aucune mutation VM, snapshot Pascal en attente selon dernier état enregistré, aucun cockpit avant fin de conception J3.**
