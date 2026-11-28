# J2-PM — dossier de conception (28/11/2026)
[DRAFT] Suite de [J2-AM](J2_AM_DESIGN_START.md) ; [TIMETABLE](../TIMETABLE.json) v0.5 provisoire. Émargement 13:30. Recontrôler CloudShop 1 Catalogue/3 Commandes v1.0 et deux ClusterIP, tunnel fermé, objets TP matin retirés ; ne pas présumer état de la répétition. Aucun changement de VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J2-PM-01 | 13:30–14:10 | [S120–S127](logging/STORYBOARD.md), brouillon |
| J2-PM-02 | 14:10–15:10 | [S128–S139](rolling-update/STORYBOARD.md), brouillon |
| J2-PM-03 | 15:10–15:50 | [S140–S147](releases/STORYBOARD.md), brouillon |
| J2-PM-04 | 15:50–16:45 | [S148–S158](gitops/STORYBOARD.md), brouillon |
| J2-PM-05 | 16:45–17:00 | [S159–S162](day-end/STORYBOARD.md), brouillon |
J2-PM-01 : 20 T/20 P prévues, six ressources, Fluentd collecteur DS et receiver, deux globs namespace cloudshop, validation isolation/données fictives, import offline PREP après cluster J1 à planifier ; deux sources distinctes ou collecte locale PARTIAL ; état app contrôlé ; garder installation pour suite et J3-07, ne pas réappliquer manifeste historique. Aucun PASS nouveau. J2-PM 40/210 min ; total 670/1260 min conçues. État de sortie prévu : CloudShop inchangé et collecte présente si conforme, tunnel fermé.
[HISTORIQUE 28/11 — J2-PM-02 conçu, voir état actif.]

J2-PM-02 : 15 T/45 P prévues, six ressources, update1.0→1.1 puis undo révision vérifiée, fenêtres trafic et preuves état/métier/logs distinctes. Import offline PREP à planifier ; aucun PASS nouveau. J2-PM 100/210 min, total 730/1260 min conçues. État de sortie prévu : 1 Catalogue/3 Commandes v1.0 et deux Services ClusterIP, historique RS/Fluentd conservés si conformes, tunnel fermé.

[HISTORIQUE 28/11 — J2-PM-03 conçu, voir état actif.]

J2-PM-03 : 20 T/20 P prévues, six ressources, 2 blue/1 green temporaires, Service distinct, prétest et patch contrôlé, canary sans poids garanti, retour et cleanup ciblé. Aucun PASS nouveau. J2-PM 140/210 min, total 770/1260 min conçues. État de sortie prévu : 1 Catalogue/3 Commandes v1.0 et deux Services ClusterIP, objets release retirés, historique RS/Fluentd conservés si conformes, tunnel fermé.

[HISTORIQUE 28/11 — J2-PM-04 conçu, voir état actif.]

J2-PM-04 : 20 T/35 P prévues, six ressources, Argo CD, deux commits publics épinglés en lecture seule, auto-sync sur sélection R2 puis dérive/selfHeal, contrôles état/HTTP/base. Pas de nouveau push, preuve historique distincte ; aucun PASS nouveau. J2-PM 195/210 min, total 825/1260 min conçues. État prévu : CloudShop 1/3 v1.0 et deux Services, GitOps R2 2 Commandes1.0 et Service, Argo/Fluentd conservés si conformes, tunnel fermé.

[DECISION formateur — 28/11/2026, après revue de la roadmap à sept phases] Ne pas interrompre la conception pour produire un échantillon de cockpit. Terminer J2 puis J3 avec le même rythme et les six ressources par bloc. Seulement après conception complète des trois jours, arbitrer si nécessaire l'échantillon de cockpit avant ou après consolidation/contrôle exhaustif des ressources ; la position exacte reste ouverte. La priorité suivante est de permettre au formateur d'exécuter personnellement toute la classe et de tester les TP dans l'ordre réel, après confirmation snapshot/restauration et préparation cohérente. Corriger, rejouer, valider, puis finaliser les trois packs et préparer les clones suivant les gates existants. Cette décision remplace toute proposition d'échantillon avant fin J2/J3 ; pas de modification des objectifs, des six ressources ou du produit cible.
[HISTORIQUE 28/11 — J2-PM-05 conçu, voir état actif.]

J2-PM-05 : 9 T/6 P prévues, bilan formatif et preuves distinctes, contrôle structurel lecture seule via SESSION GitOps, état base/R2/Fluentd et absence objets temporaires, aucune nouvelle requête/mutation. J2-PM complet 210/210 min, J2 complet 420/420 min (168 T/252 P), S75–S162 ; total 840/1260 min conçues (66.67 %, 331 T/509 P). Aucun PASS nouveau. Conserver état et preuves si conformes, recontrôler J3. Conception J3 prioritaire, cockpit ensuite.

**NEXT unique : ouvrir la conception détaillée J3-AM-01 à partir de S163 (09:00–09:15, rappel, objectifs J3 matin, limites de stockage, 10 min théorie / 5 min pratique prévues, J3-01) ; émargement 09:00, relire TIMETABLE, ADV-01 et manifests stockage historiques, recontrôler état réel prévu de fin J2 (CloudShop 1 Catalogue/3 Commandes v1.0, deux Services ClusterIP, GitOps R2 2 Commandes v1.0 et Service, Argo CD et Fluentd si conformes, tunnel fermé, objets temporaires retirés) ; concevoir rappel et inventaire stockage en lecture seule, distinguer données volatiles/persistantes et limites local-path sur une seule VM, ne pas créer de PVC/StatefulSet avant séquence J3-AM-02 ; ensuite J3-AM puis J3-PM, aucun cockpit avant fin de conception des trois jours, aucune mutation VM, snapshot Pascal en attente selon dernier état enregistré.**
