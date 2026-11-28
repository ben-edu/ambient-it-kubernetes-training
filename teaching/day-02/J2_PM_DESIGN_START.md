# J2-PM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-AM](J2_AM_DESIGN_START.md) ; [TIMETABLE](../TIMETABLE.json) v0.5 provisoire. Émargement 13:30. Recontrôler CloudShop 1 Catalogue/3 Commandes v1.0 et deux ClusterIP, tunnel fermé, objets TP matin retirés ; ne pas présumer état de la répétition. Aucun changement de VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J2-PM-01 | 13:30–14:10 | [S120–S127](logging/STORYBOARD.md), brouillon |
| J2-PM-02 | 14:10–15:10 | [S128–S139](rolling-update/STORYBOARD.md), brouillon |
| J2-PM-03 | 15:10–15:50 | À concevoir — Blue/green, canary |
| J2-PM-04 | 15:50–16:45 | À concevoir — GitOps Argo CD |
| J2-PM-05 | 16:45–17:00 | À concevoir — Validation et correction |
J2-PM-01 : 20 T/20 P prévues, six ressources, Fluentd collecteur DS et receiver, deux globs namespace cloudshop, validation isolation/données fictives, import offline PREP après cluster J1 à planifier ; deux sources distinctes ou collecte locale PARTIAL ; état app contrôlé ; garder installation pour suite et J3-07, ne pas réappliquer manifeste historique. Aucun PASS nouveau. J2-PM 40/210 min ; total 670/1260 min conçues. État de sortie prévu : CloudShop inchangé et collecte présente si conforme, tunnel fermé.
[HISTORIQUE 28/11 — J2-PM-02 conçu, voir état actif.]

J2-PM-02 : 15 T/45 P prévues, six ressources, update1.0→1.1 puis undo révision vérifiée, fenêtres trafic et preuves état/métier/logs distinctes. Import offline PREP à planifier ; aucun PASS nouveau. J2-PM 100/210 min, total 730/1260 min conçues. État de sortie prévu : 1 Catalogue/3 Commandes v1.0 et deux Services ClusterIP, historique RS/Fluentd conservés si conformes, tunnel fermé.

**NEXT unique : conception détaillée J2-PM-03 à partir de S140 (15:10–15:50, blue/green et canary, observation du trafic, 20 min théorie / 20 min TP prévues, J2-16) ; reprendre CloudShop 1 Catalogue/3 Commandes v1.0 après rollback vérifié, deux Services ClusterIP et Fluentd conservé si conforme, tunnel fermé ; concevoir versions temporaires et commutation ciblée avec selectors, observation réelle sans garantie de pondération par replicas, vérifications et retour à la base, relire sources/historique ; aucune mutation VM, snapshot Pascal en attente selon dernier état enregistré.**
