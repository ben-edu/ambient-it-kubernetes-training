# J2-AM — dossier de conception (28/11/2026)
[DRAFT] Continuité CloudShop. [TIMETABLE](../TIMETABLE.json) v0.5 provisoire, [stratégie](../../docs/pedagogy/STRATEGY.md), [J1-PM](../day-01/J1_PM_DESIGN_START.md). Garder cluster, conteneurs AM J1, namespace cloudshop, 1 Catalogue/3 Commandes, deux Services ; aucune mutation VM pendant conception. Ne pas présumer état de la répétition future.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J2-AM-01 | 09:00–09:15 | [S75–S78](rappel/STORYBOARD.md), brouillon |
| J2-AM-02 | 09:15–09:45 | À concevoir — Pods, interaction, Labels |
| J2-AM-03 | 09:45–10:35 | À concevoir — ConfigMaps et Secrets fictifs |
| J2-AM-04 | 10:35–11:25 | À concevoir — Services |
| J2-AM-05 | 11:25–12:10 | À concevoir — Jobs, YAML, ReplicaSets, DaemonSets |
| J2-AM-06 | 12:10–12:30 | À concevoir — Validation et correction |
J2-AM-01 : 10 min théorie / 5 min lecture seule apprenant prévues. J2-01 introduit, approfondir en J2-AM-02. Six catégories de ressources présentes, lab commun réutilisé sans nouveau script. Aucun PASS nouveau. Voir [HANDOFF](../../HANDOFF.md). Émargement Digiforma 09h et 13h, pauses/temps réel à cadrer.

**NEXT unique : conception détaillée J2-AM-02 à partir de S79 (09:15–09:45, Pods, interaction et Labels, 10 min théorie / 20 min TP prévues, J2-01/02/06) ; réutiliser l'état conforme observé en J2-AM-01, concevoir inspection et sélection ciblées sans altérer les selectors CloudShop ; snapshot Pascal en attente selon dernier état enregistré, aucune mutation VM.**
