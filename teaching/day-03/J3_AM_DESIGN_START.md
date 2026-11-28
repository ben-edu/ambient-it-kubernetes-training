# J3-AM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-PM](../day-02/J2_PM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 09:00. Recontrôler état réel ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-AM-01 | 09:00–09:15 | [S163–S165](storage-intro/STORYBOARD.md), brouillon |
| J3-AM-02 | 09:15–10:05 | [S166–S175](volumes/STORYBOARD.md), brouillon |
| J3-AM-03 | 10:05–10:45 | [S176–S183](stateful/STORYBOARD.md), brouillon |
| J3-AM-04 | 10:45–11:50 | [S184–S196](postgresql/STORYBOARD.md), brouillon |
| J3-AM-05 | 11:50–12:30 | [S197–S206](observability-intro/STORYBOARD.md), brouillon |
J3-AM-01 : 10 T/5 P prévues, six ressources, rappel et inventaire lecture seule, état J2 et session conservée, local-path default/WaitForFirstConsumer/Delete, absence PV/PVC et namespaces stockage/DB, provisioner convergé. Aucun PASS nouveau. J3-AM 15/210 min, total 855/1260 min conçues. État de sortie prévu identique J2, aucune création stockage, preuves conservées, tunnel fermé.

[HISTORIQUE 28/11 — J3-AM-02 conçu, voir état actif.]

J3-AM-02 : 15 T/35 P prévues, six ressources, expérience PVC vs emptyDir séparée du StatefulSet, PVC Pending puis Bound, UID avant/après, même PVC/PV/node et marqueur, aucune réécriture ni cleanup. J3-AM 65/210 min, total 905/1260 min conçues (71.83 %, 356 T/549 P). Conserver cloudshop-volumes/Deployment/Pod/PVC/PV et VSESSION ; adapter inventaire J3-AM-03, namespace distinct. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-AM-03 conçu, voir état actif.]

J3-AM-03 : 15 T/25 P prévues, six ressources, StatefulSet 2 replicas, headless, PVC/PV par ordinal, marqueurs distincts et DNS/HTTP croisés, remplacement ciblé, comparaison nom/UID/stockage et fichiers. Garder 3 PVC/PV/3 Pods stockage, sessions et base J2 ; inventaire exact adapté, pas réplication/HA prouvée. J3-AM 105/210 min, total 945/1260 min conçues (75 %, 371 T/574 P). Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-AM-04 conçu, voir état actif.]

J3-AM-04 : 20 T/45 P prévues, six ressources, Primary/Standby PostgreSQL17.12, deux PV/agents distincts, pg_basebackup, preuve streaming async et marqueur post-bootstrap écrit Primary lu Standby. Conserver 5 PVC/PV/7Gi demandés, 5 Pods stockage/DB et quatre sessions avec base J2. J3-AM 170/210 min, total 1010/1260 min conçues (80.16 %, 391 T/619 P). Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-AM-05 conçu, voir état actif.]

J3-AM-05 : 24 T/16 P prévues, six ressources, concepts OTel/3 signaux et stratégie, lecture gate DB/J2, log existant comparé à receiver Fluentd, top si disponible, synthèse avec limites. Aucun nouvel outil ou trafic métier. Conserver intégralement état J3-AM04 et sessions pendant pause. J3-AM complet en brouillon 210/210 min, total 1050/1260 min (83.33 %, 415 T/635 P), 206 slides, 28 blocs. Aucun PASS nouveau. Dossier matin archivé en brouillon, suite [J3-PM](J3_PM_DESIGN_START.md).

**NEXT unique : conception détaillée J3-PM-01 à partir de S207 (13:30–14:15, Fluentd : collecter des logs réels, 15 min théorie / 30 min TP prévues, J3-07 Déployer collecteur de logs Fluentd) ; émargement 13:30, reprise après pause avec SESSION/VSESSION/SSESSION/DSESSION réelles et contrôle base J2 + stockage/DB J3-AM (3 Pods stockage test + 2 PostgreSQL, 5 couples PVC/PV/7Gi demandés, marqueurs et streaming async si constatés), aucune nouvelle baseline ; relire J2-PM-01 et ses manifests/probe.py/verify.sh, preuves historiques ADV-04a et syllabus ; réutiliser Fluentd J2 existant (DaemonSet 3 collecteurs/Deployment receiver 1/Service interne24224, scope cloudshop seul), expliciter déploiement déjà réalisé J2 et inspection configuration/source CRI/forward/buffer/receiver, éviter seconde pile et reapply aveugle ; concevoir preuve nouvelle par marqueurs HTTP fictifs ciblés, source et receiver réels avec UID/instance/path et nodes distincts si placement le permet, distinguer PARTIEL et absence/rotation, pas collecte DB/GitOps/traces/stockage durable ni zéro perte revendiqués ; respecter base/objets/sessions et préparer transition Prometheus J3-PM-02, aucun déploiement Prometheus/Grafana/OTel avant leurs blocs, aucune mutation VM pendant conception, snapshot Pascal en attente selon dernier état enregistré, aucun cockpit avant fin de conception J3.**
