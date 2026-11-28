# J3-AM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-PM](../day-02/J2_PM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 09:00. Recontrôler état réel ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-AM-01 | 09:00–09:15 | [S163–S165](storage-intro/STORYBOARD.md), brouillon |
| J3-AM-02 | 09:15–10:05 | [S166–S175](volumes/STORYBOARD.md), brouillon |
| J3-AM-03 | 10:05–10:45 | À concevoir — StatefulSet |
| J3-AM-04 | 10:45–11:50 | À concevoir — PostgreSQL répliqué |
| J3-AM-05 | 11:50–12:30 | À concevoir — Observabilité |
J3-AM-01 : 10 T/5 P prévues, six ressources, rappel et inventaire lecture seule, état J2 et session conservée, local-path default/WaitForFirstConsumer/Delete, absence PV/PVC et namespaces stockage/DB, provisioner convergé. Aucun PASS nouveau. J3-AM 15/210 min, total 855/1260 min conçues. État de sortie prévu identique J2, aucune création stockage, preuves conservées, tunnel fermé.

[HISTORIQUE 28/11 — J3-AM-02 conçu, voir état actif.]

J3-AM-02 : 15 T/35 P prévues, six ressources, expérience PVC vs emptyDir séparée du StatefulSet, PVC Pending puis Bound, UID avant/après, même PVC/PV/node et marqueur, aucune réécriture ni cleanup. J3-AM 65/210 min, total 905/1260 min conçues (71.83 %, 356 T/549 P). Conserver cloudshop-volumes/Deployment/Pod/PVC/PV et VSESSION ; adapter inventaire J3-AM-03, namespace distinct. Aucun PASS nouveau.

**NEXT unique : conception détaillée J3-AM-03 à partir de S176 (10:05–10:45, StatefulSet : identités, stockage et limites, 15 min théorie / 25 min TP prévues, J3-02) ; reprendre état prévu J2 et expérience J3-AM-02 conservée : namespace cloudshop-volumes, Deployment volumes/1 Pod test, PVC data-volumes/PV local-path 1Gi Bound et marqueur, SESSION GitOps et VSESSION/UID/preuves ; recontrôler ce volume précisément, ne pas réutiliser la garde zéro PV/PVC ; relire ADV-01 et storage-probe.yaml, concevoir StatefulSet avec Service headless et volumeClaimTemplates dans namespace distinct cloudshop-storage, identité ordinale/DNS et stockage par réplica, remplacement ciblé avec même nom/UID différent et même claim/PV si conforme, démontrer sans prétendre réplication de données/HA ; décider conservation et inventaire pour PostgreSQL J3-AM-04, aucun delete PVC/PV/namespace à l’aveugle, aucune mutation VM, snapshot Pascal en attente selon dernier état enregistré, aucun cockpit avant fin de conception J3.**
