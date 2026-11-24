# J1-AM — dossier initial de conception (24/11/2026)
[PROPOSAL / DRAFT] Point de passage vers conception, non livrable final. Sources : [TIMETABLE v0.5](../TIMETABLE.json), [stratégie](../../docs/pedagogy/STRATEGY.md), [runbook](../COURSE_RUNBOOK.md), [preuves ENV-01](../../tests/CLOUDSHOP_ENV01.md). Ne pas changer les horaires sans répétition. Supports français, préparation formateur en persan.

## Scénario de classe
| Bloc | Créneau provisoire | Ce que le formateur fait apprendre | Base de preuve ou limite |
|---|---|---|---|
| J1-AM-01 | 09:00–09:15 | Accueil, attentes, objectifs, méthode, vérification accès | Pas de test applicatif nécessaire ; accès stagiaires non validé |
| J1-AM-02 | 09:15–09:30 | Deux schémas CloudShop, même commande, processus et dépendance, prédiction | CS-03c/08e équivalence, CS-06 dégradation, captures CS-05 décrites |
| J1-AM-03 | 09:30–10:00 | Les 12 facteurs (20 min), extraction progressive (10 min) ; liens avec TP | CS-04/08f config, CS-05 version ; ne pas prétendre que les 12 sont tous pratiqués |
| J1-AM-04 | 10:00–10:45 | Docker/containerd, image/conteneur, pull/run monolithe, inspect/logs/exec, stop/start | CS-01, CS-07d ; CS-02 preuves partielles, arrêt 137/timeout à encadrer |
| J1-AM-05 | 10:45–11:45 | Build des deux images, réseau/alias, config, évolution indépendante, panne/reprise | CS-03/04/05/06 et CS-08e/f ; temps de build/run partiels |
| J1-AM-06 | 11:45–12:30 | Registres public/privé, tag/digest/couches, push/pull, synthèse besoin orchestration | CS-07 validé techniquement ; pull avec cache, accès depuis hôte neuf non démontré |

## Production des six ressources
Créer progressivement le storyboard visuel, script oral français complet synchronisé, guide pédagogique, fiche TP apprenant, corrigé distinct et environnement reproductible. Pour chaque slide/séquence : objectifs, explication technique persane, visuel exact, parole française intégrale, gestes/questions/réponses/transitions, commandes expliquées si utiles, observation attendue vs réelle, dépannage, plan B, durée. Pas de support final avant preuves et gates ; conserver le modèle Ambient IT à inspecter.

## Limite du travail technique immédiat
Les fonctions centrales ont été exécutées et les preuves sont consignées. La conception peut débuter. CS-08 reste partiel (réseau d'origine conservé, version/panne non rejouées), CS-09 pics et durées create/run manquants, CS-02 preuves partielles ; regrouper à la répétition du scénario réel. Ne pas relancer de tests simplement parce qu'une mesure secondaire manque. Les TP Kubernetes, GitOps, stockage et observabilité des blocs suivants ne sont pas validés. Les tests lourds nécessaires au dimensionnement avant 30/11 restent prioritaires.

## Unité J1-AM-01 conçue en brouillon
[OBSERVED documentaire] [Storyboard](accueil/STORYBOARD.md), [script intégral FR](accueil/SCRIPT_FR.md), [guide FA](accueil/GUIDE_FA.md), [repères apprenant](accueil/REPERE_APPRENANT.md), trois SVG dans teaching/assets/j1-am-01. Aucun PPTX final ni validation de classe. Revue formateur puis J1-AM-02. Timing canonique inchangé. Pour cette unité d'accueil sans TP, le corrigé et lab ne sont pas des exercices artificiels ; ils seront produits au premier TP.

## Prochaine unité (historique de lancement)
J1-AM-01 — accueil, 15 min. Reprendre script provisoire du runbook, en faire une séquence complète synchronisée aux visuels avec tour de table de quatre stagiaires et contrôle d'accès. Ensuite J1-AM-02 — architecture CloudShop, théorie sans terminal au départ. Ne pas exiger que le formateur lance de nouvelles commandes pour commencer ces deux unités. Ce dossier n'est ni le script complet ni le PPTX final, et les durées ne sont pas mesurées.

## Unité J1-AM-02 conçue en brouillon
[DRAFT] [Storyboard S04–S08](architecture/STORYBOARD.md), [script](architecture/SCRIPT_FR.md), [guide](architecture/GUIDE_FA.md), [repères](architecture/REPERE_APPRENANT.md), [correction](architecture/CORRECTION_FR.md). Cinq SVG. 30/210 min conçues en brouillon (pas répétées). [DECISION] [Architecture de livraison](../../docs/pedagogy/DELIVERY_ARCHITECTURE.md) approuvée. Suite J1-AM-03.

## Revue visuelle (24/11)
[OBSERVED] v0.1 rejetée ; v0.2 S01–S08 proposée avec illustrations dominantes. Les 30 minutes conçues restent en brouillon, non approuvées visuellement. Revue avant J1-AM-03.

## J1-AM-03
[DRAFT] [Séquence complète](factors/STORYBOARD.md) 30 min, 12 facteurs et extraction. 60/210 minutes conçues, non répétées. S01–S08 acceptées pour poursuivre seulement, qualité à améliorer. Suite Docker.

## J1-AM-04
[DRAFT] [Premier TP Docker](docker/STORYBOARD.md), S16–S21, script FR, guide FA, fiche apprenant, corrigé privé et préparation laboratoire. 105/210 min conçues, non répétées. Aucun test nouveau. Suite J1-AM-05.

## J1-AM-05
[DRAFT] [Microservices](microservices/STORYBOARD.md) 60 min, S22–S28, ressources séparées. 165/210 min conçues, non répétées. Suite J1-AM-06.

## J1-AM-06
[DRAFT] [Registres](registries/STORYBOARD.md), 45 min, S29–S34. 210/210 minutes conçues en brouillon, ni répétition ni exports finaux. Mesures lourdes et distribution restent ouvertes.

[OBSERVED documentaire] Aperçu cumulatif local de 34 slides assemblé, 34 pages 16:9 et signets vérifiés. S29–S34 planche inspectée. Aucun PPTX final, ni approbation visuelle finale, ni répétition. Les sources éditables restent dans teaching/assets et les scripts/TP dans teaching/day-01.
