# J3-AM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-PM](../day-02/J2_PM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 09:00. Recontrôler état réel ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-AM-01 | 09:00–09:15 | [S163–S165](storage-intro/STORYBOARD.md), brouillon |
| J3-AM-02 | 09:15–10:05 | [S166–S175](volumes/STORYBOARD.md), brouillon |
| J3-AM-03 | 10:05–10:45 | [S176–S183](stateful/STORYBOARD.md), brouillon |
| J3-AM-04 | 10:45–11:50 | À concevoir — PostgreSQL répliqué |
| J3-AM-05 | 11:50–12:30 | À concevoir — Observabilité |
J3-AM-01 : 10 T/5 P prévues, six ressources, rappel et inventaire lecture seule, état J2 et session conservée, local-path default/WaitForFirstConsumer/Delete, absence PV/PVC et namespaces stockage/DB, provisioner convergé. Aucun PASS nouveau. J3-AM 15/210 min, total 855/1260 min conçues. État de sortie prévu identique J2, aucune création stockage, preuves conservées, tunnel fermé.

[HISTORIQUE 28/11 — J3-AM-02 conçu, voir état actif.]

J3-AM-02 : 15 T/35 P prévues, six ressources, expérience PVC vs emptyDir séparée du StatefulSet, PVC Pending puis Bound, UID avant/après, même PVC/PV/node et marqueur, aucune réécriture ni cleanup. J3-AM 65/210 min, total 905/1260 min conçues (71.83 %, 356 T/549 P). Conserver cloudshop-volumes/Deployment/Pod/PVC/PV et VSESSION ; adapter inventaire J3-AM-03, namespace distinct. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-AM-03 conçu, voir état actif.]

J3-AM-03 : 15 T/25 P prévues, six ressources, StatefulSet 2 replicas, headless, PVC/PV par ordinal, marqueurs distincts et DNS/HTTP croisés, remplacement ciblé, comparaison nom/UID/stockage et fichiers. Garder 3 PVC/PV/3 Pods stockage, sessions et base J2 ; inventaire exact adapté, pas réplication/HA prouvée. J3-AM 105/210 min, total 945/1260 min conçues (75 %, 371 T/574 P). Aucun PASS nouveau.

**NEXT unique : conception détaillée J3-AM-04 à partir de S184 (10:45–11:50, installation PostgreSQL et réplication à prouver, 20 min théorie / 45 min TP prévues, J3-03) ; reprendre état prévu J2 intact et 3 couples PVC/PV local-path 1Gi conservés : cloudshop-volumes Deployment volumes/1 Pod et data-volumes, cloudshop-storage StatefulSet stockage/2 Pods et data-stockage-0/1, Service headless, marqueurs et SESSION/VSESSION/SSESSION réelles ; recontrôler identités et inventaire exact (adapter retained/extra_pairs pour les futurs PVC DB), ne pas relancer garde zéro volumes ni créer de nouvelle baseline ; relire ADV-02 et manifests postgres-primary.yaml/postgres-standby.yaml, cache DaaS et smoke historique ; concevoir PostgreSQL 17.12 primary/standby avec stockage distinct, placement sur deux nodes logiques, secrets fictifs générés hors logs, CIDR réel et garde de capacité, preuve pg_is_in_recovery/pg_stat_replication streaming et donnée écrite primaire lue standby, réplication asynchrone sans prétention failover automatique/HA physique, aucun raccordement métier CloudShop ; prévoir temps/init/cache/diagnostic et conservation ciblée pour observabilité, aucune mutation VM, snapshot Pascal en attente selon dernier état enregistré, aucun cockpit avant fin de conception J3.**
