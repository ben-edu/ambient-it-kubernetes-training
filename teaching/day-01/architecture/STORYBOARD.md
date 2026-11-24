# J1-AM-02 — Monolithe et microservices
[DRAFT 24/11/2026] 09:15–09:30, J1-01, 15 min de théorie guidée ; aucune commande ni pratique autonome. [TIMETABLE](../../TIMETABLE.json), [spécification](../../../docs/architecture/CLOUDSHOP_J1_AM_SPEC.md), [preuves](../../../tests/CLOUDSHOP_ENV01.md). Les preuves sont antérieures, pas des résultats des stagiaires. 

| Slide | Temps prévu | Message | Visuel et geste | Interaction |
|---|---|---|---|---|
| J1-AM-02-S04 | 09:15–09:17 (2 min) | Même fonction visible, deux responsabilités | [S04](../../assets/j1-am-02/S04.svg), client, ordinateur, boutique, clavier et panier ; 25 € × 2 ; pointer de gauche à droite | Identifier les deux fonctions |
| J1-AM-02-S05 | 09:17–09:20 (3 min) | Monolithe : une unité de déploiement | [S05](../../assets/j1-am-02/S05.svg), client/ordinateur → frontière avec boutique et panier, appel interne ; tracer la frontière | Que redéploie-t-on pour changer Commandes ? |
| J1-AM-02-S06 | 09:20–09:23 (3 min) | Microservices : deux unités, un contrat réseau | [S06](../../assets/j1-am-02/S06.svg), mêmes pictogrammes, frontières séparées, HTTP, deux frontières | Le navigateur doit-il appeler directement Commandes ? |
| J1-AM-02-S07 | 09:23–09:27 (4 min) | Indépendance de déploiement ≠ indépendance fonctionnelle | [S07](../../assets/j1-am-02/S07.svg), prédictions puis états panne/upgrade ; masquer résultat oralement jusqu'à réponse ou dessiner avant affichage | Peut-on consulter ? commander ? quel service remplacer ? |
| J1-AM-02-S08 | 09:27–09:30 (3 min) | Choix selon contexte, compromis | [S08](../../assets/j1-am-02/S08.svg), deux architectures illustrées et pictogrammes de compromis | Choisir pour petite application ou besoin d'évolution séparée, justifier |

[Script FR](SCRIPT_FR.md) minuté ; [guide FA](GUIDE_FA.md) ; [repères apprenant](REPERE_APPRENANT.md) ; [correction réservée](CORRECTION_FR.md). Les TP de vérification viennent J1-AM-04/05, pas ici. SVG originaux éditables, 1280×720, maquettes sans logo, pas captures. Contraste et modèle SRC-03 à valider. S07 présente observations CS-05/06 clairement étiquetées et prédiction d'arrêt monolithe (CS-02 preuves partielles), pas de capture inventée. Révélation orale/dessin ou animation à définir après inspection du modèle. Durées non répétées.

[DECISION] Maquettes v0.1 rejetées. v0.2 : les pictogrammes portent le sens, limites d'architecture et flèches conservées. S07 illustre seulement les faits CS-05/06 ; prédiction de panne monolithe reste orale. S08 garde le comparatif oral complet, pas besoin de tout écrire sur la slide. Gate visuel ouvert ; durée inchangée.

[DRAFT] v0.2.1 : corrections de lisibilité après premier rendu, mêmes IDs, messages, script et temps. Aperçu PDF/planche pour revue ; approbation ouverte.
