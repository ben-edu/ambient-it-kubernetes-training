# Stratégie pédagogique — CloudShop

[DECISION 2026-11-24] Approuvée par le formateur. Le programme officiel SRC-01 (08/09/2026), guide SRC-02, 44 rubriques et objectif global 60 % pratique / 40 % théorie restent inchangés. La stratégie est approuvée, pas les résultats techniques.

## Progression
Unité de conception : demi-journée, non un support/TP isolé par mot du syllabus. CloudShop : boutique fictive, Catalogue et Commandes au départ, mêmes fonctions dans monolithe et services, déploiements et dépendances comparables. Code préparé, aucun apprentissage de programmation exigé. Pas de gateway, paiement réel, authentification ou outil additionnel sans objectif justifié. Prototype réservation Python antérieur exclu du parcours, historique conservé.

| Unité | Parcours |
|---|---|
| J1-AM | J1-01..03 théorie visuelle, puis J1-04..08 TP Docker intégré, sans kubectl. |
| J1-PM | Besoin d'orchestration, création cluster k3d multi-nœud logique, architecture, requête kubectl, déploiement, exposition, scale de CloudShop. |
| J2-AM | Objets, configuration, réseau, labels, jobs, réplication. |
| J2-PM | Journaux distribués, mises à jour/rollback, blue/green, canary, GitOps Argo CD. |
| J3-AM | Persistance, StatefulSet, base distribuée (preuve de réplication si revendiquée), introduction observabilité. |
| J3-PM | Fluentd, Prometheus, OpenTelemetry Operator, Grafana, diagnostic, évaluation. |

J1-AM : accueil, trois notions (monolithe/microservices, les 12 facteurs officiels tous expliqués avec regroupement pédagogique non officiel, extraction progressive), questions et prédictions sans terminal. Puis Docker/containerd, pull/run monolithe, logs/exec/inspect, stop/start, build images Catalogue/Commandes, échanges réseau, configuration, changement ciblé, panne contrôlée, registre public/privé (modalité à tester). Les facteurs non pratiqués le matin sont reliés aux TP ultérieurs. Synthèse : besoin de gérer beaucoup de conteneurs. K3d est l'environnement, pas un thème supplémentaire. Distinguer microservice/image/conteneur/Pod ; processus actif ne garantit pas disponibilité d'une fonction dépendante.

## Six ressources obligatoires — décision explicite
| Ressource | Usage |
|---|---|
| Support de présentation | PPTX visuel, français, modèle Ambient IT après inspection, schémas, symboles, images pertinentes. |
| Script oral du formateur | Français simple, naturel, synchronisé aux IDs des slides ; explications, questions, pauses, transitions et étapes d'animation. |
| Guide pédagogique | Objectifs, séquençage, temps, conduite de groupe, critères d'apprentissage et plan B. |
| TP apprenant | Fiche illustrée, commandes exactes, prédiction, observation, vérification ; sans corrigé prématuré. |
| Corrigé formateur | Fichier distinct, solutions, résultats constatés, dépannage, aides/bonus, rollback, durées mesurées, preuves. |
| Environnement de laboratoire | Code, images versionnées, manifestes/configuration, préparation et reset reproductibles, dépendances, accès sûrs. |

Les six catégories sont obligatoires à l'échelle du cours, indexées pour chaque demi-journée avec réutilisation des ressources communes. Ne jamais réduire la livraison à PPTX + script. QCM, support numérique, Digiforma et obligations du guide conservés.

## Niveau de détail obligatoire des ressources
[DECISION 24/11/2026] Appliquer l'[exigence de conception détaillée](../../PROJECT_RULES.md) : script oral français intégral par séquence/slide, préparation persane du formateur, déroulé précis des actions et interactions, explication des commandes, diagnostic, transitions et temps. Les phrases provisoires du chat ne sont pas des scripts livrables. Double gate technique et pédagogique distinct ; répétition et approbation explicite.

## Réalisation
Stratégie approuvée → spécification/architecture CloudShop → scénario et prototype minimal → exécution réelle/mesures/correction/répétition → storyboard visuel et script → six ressources → contrôle qualité → répétition générale/livraison. Itérer scénario et laboratoire dès le début ; pas de PPTX final avant preuves des TP associés. Anticiper tests lourds J3 pour dimensionnement et échéance 30/11. Roadmap P0–P10 conservée.
Chaque notion/TP : pourquoi, quoi, comment, vérification, diagnostic. Démo guidée avant autonomie ; prédire → manipuler → observer → expliquer → vérifier. Une idée nouvelle à la fois. PREP distinct de CLASS ; aucun PASS sans preuves réelles, mesurer durée/CPU/RAM/disque et reset, répéter état propre. Temps provisoires, pauses et émargement à cadrer ; pas de pratique fictive.
GitHub seul référentiel ; chat pilotage, CloudShop, demi-journées et infrastructure selon besoin. Lire HANDOFF/règles/roadmap/stratégie/design avant travail. Mettre à jour et relire les fichiers après décision ou preuve, puis prochaine action unique. Supports français, accompagnement persan. Voir [design visuel](VISUAL_DESIGN_SYSTEM.md).

## Formats de livraison approuvés
[DECISION 24/11/2026] Voir [architecture de livraison](DELIVERY_ARCHITECTURE.md) : cockpit HTML hors ligne privé, trois PPTX, PDFs, packs formateur/apprenant/laboratoire, ZIP complet privé, sources cohérentes Git. Aucun changement du syllabus ni des six ressources.
