# J1-AM-05 — construction des microservices
[DRAFT] 10:45–11:45 ; 6 min théorie / 54 min TP ; J1-06/07, LAB-01 suite. Monolithe actif de J1-AM-04. Aucun code Python à écrire. [Spécification](../../../docs/architecture/CLOUDSHOP_J1_AM_SPEC.md), [preuves](../../../tests/CLOUDSHOP_ENV01.md), [protocole](../../../labs/cloudshop/README.md).
| Slide | Temps | Objectif et action |
|---|---|---|
| J1-AM-05-S22 | 10:45–10:51 | [Du Dockerfile à l’image](../../assets/j1-am-05/S22.svg) — Comprendre FROM, COPY, RUN, USER, CMD |
| J1-AM-05-S23 | 10:51–11:02 | [Deux images, deux responsabilités](../../assets/j1-am-05/S23.svg) — Construire les images 1.0 |
| J1-AM-05-S24 | 11:02–11:12 | [Un réseau privé relie les services](../../assets/j1-am-05/S24.svg) — Créer le bridge, démarrer les deux services |
| J1-AM-05-S25 | 11:12–11:20 | [Même boutique, deux chemins](../../assets/j1-am-05/S25.svg) — DNS, HTTP, équivalence métier |
| J1-AM-05-S26 | 11:20–11:28 | [Changer le réglage, garder l’image](../../assets/j1-am-05/S26.svg) — SHOP_MESSAGE, même image |
| J1-AM-05-S27 | 11:28–11:38 | [Mettre à jour Commandes uniquement](../../assets/j1-am-05/S27.svg) — Build 1.1, remplacement ciblé |
| J1-AM-05-S28 | 11:38–11:45 | [Une panne partielle, puis la reprise](../../assets/j1-am-05/S28.svg) — Stop, 503, start, 200 |
S22 montrer le fichier réel préparé ; S23 suivre les couches et les artefacts séparés ; S24 pointer alias DNS et port loopback ; S25 suivre appel interne vs HTTP ; S26 et S27 prédire les IDs avant révélation ; S28 faire prédire les réponses avant montrer l'état dégradé. Les SVG sont des illustrations, pas des captures ; résultats attendus distingués des preuves ENV-01. [Script](SCRIPT_FR.md), [guide FA](GUIDE_FA.md), [TP](TP_FR.md), [corrigé](CORRECTION_FR.md), [PREP](PREP_LAB.md). Temps à répéter, template officiel ouvert.
[DRAFT] Sept SVG illustrés et [aperçu HTML autonome](../../assets/j1-am-05/preview.html). Premier rendu inspecté, espacements S24/S26/S28 corrigés. Modèle officiel, revue finale et répétition ouverts.

[C02] S23/S27 labels 1.0/1.1 dans les schémas = version applicative, pas tag exact ; noms de tags class-* et garde dans TP et script FR. S28 contrôle retained. Chemin canonique DaaS, aucune révision du contenu illustré nécessaire pour cette distinction ; revue visuelle globale C04 ouverte.
