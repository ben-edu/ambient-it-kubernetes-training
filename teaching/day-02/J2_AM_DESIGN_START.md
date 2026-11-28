# J2-AM — dossier de conception (28/11/2026)
[DRAFT] Continuité CloudShop. [TIMETABLE](../TIMETABLE.json) v0.5 provisoire, [stratégie](../../docs/pedagogy/STRATEGY.md), [J1-PM](../day-01/J1_PM_DESIGN_START.md). Garder cluster, conteneurs AM J1, namespace cloudshop, 1 Catalogue/3 Commandes, deux Services ; aucune mutation VM pendant conception. Ne pas présumer état de la répétition future.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J2-AM-01 | 09:00–09:15 | [S75–S78](rappel/STORYBOARD.md), brouillon |
| J2-AM-02 | 09:15–09:45 | [S79–S85](pods-labels/STORYBOARD.md), brouillon |
| J2-AM-03 | 09:45–10:35 | [S86–S95](configuration/STORYBOARD.md), brouillon |
| J2-AM-04 | 10:35–11:25 | [S96–S105](services/STORYBOARD.md), brouillon |
| J2-AM-05 | 11:25–12:10 | [S106–S114](controllers/STORYBOARD.md), brouillon |
| J2-AM-06 | 12:10–12:30 | [S115–S119](validation/STORYBOARD.md), brouillon |
J2-AM-01 : 10 min théorie / 5 min lecture seule apprenant prévues. J2-01 introduit, approfondir en J2-AM-02. Six catégories de ressources présentes, lab commun réutilisé sans nouveau script. Aucun PASS nouveau. Voir [HANDOFF](../../HANDOFF.md). Émargement Digiforma 09h et 13h, pauses/temps réel à cadrer.

[HISTORIQUE 28/11 — J2-AM-02 conçu, voir état actif.]

J2-AM-02 : 10 min théorie / 20 min TP prévues ; six ressources, selectors sur labels existants, inspection, logs, exec cat, comparaison Service/EndpointSlices. Aucun nouvel objet ni changement de label. État de sortie inchangé. J2-AM 45/210 min ; total 465/1260 min conçues en brouillon. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J2-AM-03 conçu, voir état actif.]

J2-AM-03 : 15 min théorie / 35 min TP prévues, six ressources, ConfigMap A/B via env, Secret factice et probe env/volume, retour configuration initiale, nettoyage ciblé et ordre interne. Contrôles locaux documentés ; aucun PASS nouveau. J2-AM 95/210 min ; total 515/1260 min conçues en brouillon.

[HISTORIQUE 28/11 — J2-AM-04 conçu, voir état actif.]

J2-AM-04 : 20 min théorie / 30 min TP prévues, six ressources, ClusterIP, NodePort local sous condition isolation, headless, observation LB existant, nettoyage ciblé et ordre interne. Contrôles locaux documentés ; aucun PASS nouveau. J2-AM 145/210 min ; total 565/1260 min conçues en brouillon.

[HISTORIQUE 28/11 — J2-AM-05 conçu, voir état actif.]

J2-AM-05 : 20 min théorie / 25 min TP prévues, six ressources, Job calcul fini, RS autonome 1→3, DS par nœud, nettoyage ciblé et ordre interne. Contrôles locaux documentés ; aucun PASS nouveau. J2-AM 190/210 min ; total 610/1260 min conçues en brouillon.

[HISTORIQUE 28/11 — J2-AM-06 conçu, voir état actif.]

J2-AM-06 : 9 min théorie / 11 min TP prévues, six ressources, validation formative, YAML/spec/status, endpoints, /info et commande simulée, correction et transition. Aucun PASS nouveau. J2-AM COMPLET EN BROUILLON S75–S119 ; 210/210 min (84 T/126 P prévues), total 630/1260 min conçues. État de sortie prévu : 1 Catalogue/3 Commandes v1.0, deux Services ClusterIP, aucun objet temporaire des TP, tunnel fermé, cluster et conteneurs AM conservés. Recontrôle à 13:30 ; aucun état réel présumé.

**NEXT unique : conception détaillée J2-PM-01 à partir de S120 (13:30–14:10, installation guidée d’un gestionnaire de journaux distribués, 20 min théorie / 20 min TP prévues, J2-12) ; émargement 13:30 et recontrôle de CloudShop 1 Catalogue/3 Commandes v1.0, deux Services ClusterIP, tunnel fermé ; relire preuves ADV-04a et sources Fluentd, adapter la collecte au CloudShop réel et aux images DaaS, distinguer PREP/CLASS et J3, aucune mutation VM ; snapshot Pascal en attente selon dernier état enregistré.**
