# J3-AM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-PM](../day-02/J2_PM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 09:00. Recontrôler état réel ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-AM-01 | 09:00–09:15 | [S163–S165](storage-intro/STORYBOARD.md), brouillon |
| J3-AM-02 | 09:15–10:05 | À concevoir — Volumes, PV/PVC |
| J3-AM-03 | 10:05–10:45 | À concevoir — StatefulSet |
| J3-AM-04 | 10:45–11:50 | À concevoir — PostgreSQL répliqué |
| J3-AM-05 | 11:50–12:30 | À concevoir — Observabilité |
J3-AM-01 : 10 T/5 P prévues, six ressources, rappel et inventaire lecture seule, état J2 et session conservée, local-path default/WaitForFirstConsumer/Delete, absence PV/PVC et namespaces stockage/DB, provisioner convergé. Aucun PASS nouveau. J3-AM 15/210 min, total 855/1260 min conçues. État de sortie prévu identique J2, aucune création stockage, preuves conservées, tunnel fermé.

**NEXT unique : conception détaillée J3-AM-02 à partir de S166 (09:15–10:05, volumes, PV/PVC, données après recréation du Pod, 15 min théorie / 35 min TP prévues, J3-01) ; reprendre état prévu J2 conservé et inventaire J3-AM-01 conforme (local-path default, rancher.io/local-path, WaitForFirstConsumer, Delete, zéro PV/PVC, namespaces stockage/DB absents, provisioner convergé), relire ADV-01 et storage-probe.yaml ; concevoir expérience de fichiers distincte et reproductible emptyDir vs PVC, provisionnement dynamique, UID Pod avant/après, même PVC/PV et preuve fichier, limiter au namespace/objets dédiés, expliquer Delete/RWO/topologie locale et non HA, distinguer remplacement Pod de restart conteneur ; séparer objectif persistance de StatefulSet J3-AM-03, décider état de sortie/retour ciblé sans supprimer données à l’aveugle ; aucune mutation VM, snapshot Pascal en attente selon dernier état enregistré, aucun cockpit avant fin de conception J3.**
