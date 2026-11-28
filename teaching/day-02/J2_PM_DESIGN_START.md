# J2-PM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-AM](J2_AM_DESIGN_START.md) ; [TIMETABLE](../TIMETABLE.json) v0.5 provisoire. Émargement 13:30. Recontrôler CloudShop 1 Catalogue/3 Commandes v1.0 et deux ClusterIP, tunnel fermé, objets TP matin retirés ; ne pas présumer état de la répétition. Aucun changement de VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J2-PM-01 | 13:30–14:10 | [S120–S127](logging/STORYBOARD.md), brouillon |
| J2-PM-02 | 14:10–15:10 | À concevoir — Deployments, rolling update, rollback |
| J2-PM-03 | 15:10–15:50 | À concevoir — Blue/green, canary |
| J2-PM-04 | 15:50–16:45 | À concevoir — GitOps Argo CD |
| J2-PM-05 | 16:45–17:00 | À concevoir — Validation et correction |
J2-PM-01 : 20 T/20 P prévues, six ressources, Fluentd collecteur DS et receiver, deux globs namespace cloudshop, validation isolation/données fictives, import offline PREP après cluster J1 à planifier ; deux sources distinctes ou collecte locale PARTIAL ; état app contrôlé ; garder installation pour suite et J3-07, ne pas réappliquer manifeste historique. Aucun PASS nouveau. J2-PM 40/210 min ; total 670/1260 min conçues. État de sortie prévu : CloudShop inchangé et collecte présente si conforme, tunnel fermé.
**NEXT unique : conception détaillée J2-PM-02 à partir de S128 (14:10–15:10, Deployments, rolling update et rollback, 15 min théorie / 45 min TP prévues, J2-13/14/15) ; réutiliser CloudShop 1 Catalogue/3 Commandes v1.0 et deux Services ClusterIP, collecte Fluentd J2-PM-01 conservée si conforme, tunnel fermé ; relire code/images v1.0/v1.1 et preuves historiques, concevoir update/rollback ciblés avec vérifications d’identité, version, HTTP et logs, sans promesse zéro interruption ; aucune mutation VM, snapshot Pascal en attente selon dernier état enregistré.**
