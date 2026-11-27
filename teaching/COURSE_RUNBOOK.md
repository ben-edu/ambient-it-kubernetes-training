# Ambient IT — Kubernetes (7–9 décembre 2026) — RUNBOOK VIVANT

## Priorité active — 26/11/2026
[DECISION formateur 26/11/2026 — priorité active] Reporter ENV03-05 et tout contact/courriel à Pascal. Aucun clone demandé maintenant. Terminer d'abord la conception détaillée des trois jours (six ressources, 44 rubriques, parcours CloudShop, timing et critères) ; puis le formateur exécutera lui-même la classe intégrale du premier au dernier slide et TP sur la VM maître ENV-03 fournie par Ambient IT, depuis l'état propre DAAS_GOLDEN_RESET_PASS, comme en conditions de cours. Mesurer temps réels, vérifier fonctionnement, accès navigateur, compréhension et oral français, enchaînement des TP, transitions, incidents, corrections et reset ; corriger les ressources et rejouer les points affectés. Après satisfaction et approbation explicite du formateur, remettre ENV-03 dans l'état initial de classe vérifié, sans cluster/secret/kubeconfig de test, avec pack final expurgé et cache contrôlé. Seulement alors reprendre ENV03-05 (message à Pascal, clone pilote, modalités de 4 stagiaires et VM formateur, identité/isolation/restore). Aucun envoi sans accord. Cette décision remplace le séquencement précédent proposant contact/clone avant répétition générale ; elle ne supprime pas les gates fournisseur ni les validations techniques ciblées nécessaires à la conception. ENV-01 préservé. Aucun nouveau déploiement immédiat sur ENV-03.
[NEXT] Conception J1-PM, commencer par J1-PM-01 (13:30–13:50, créneau provisoire TIMETABLE v0.5) : besoin d'orchestration et clusters local/datacenter/cloud, continuité CloudShop J1-AM S01–S34. Préparer scénario visuel, oral FR intégral, guide FA, activité apprenant, correction et lien ressources lab selon stratégie ; poursuivre les autres blocs J1-PM puis J2/J3. Vérifier état de départ de chaque TP et transitions ; pas de supports finaux validés avant répétition. La décision présente ne modifie pas les créneaux ni les exigences officielles.

## Révision active 24/11/2026
[DECISION] [STRATEGY](../docs/pedagogy/STRATEGY.md), [VISUAL_DESIGN_SYSTEM](../docs/pedagogy/VISUAL_DESIGN_SYSTEM.md). CloudShop Catalogue/Commandes remplace réservation. J1-AM : accueil, J1-01..03 théorie visuelle, puis J1-04..08 TP Docker intégré (pull/run monolithe, interaction/panne, build des services, config et registre). Conclusion besoin d'orchestration ; J1-PM création cluster et même app. Timing canonique v0.5 provisoire. Les anciennes propositions détaillées incompatibles sont historiques. Six ressources obligatoires ; aucun support final avant preuve et validation visuelle.

**Version de conception 0.1 — 23/11/2026 — [PROPOSAL], en évolution, non répétée en conditions réelles.**
Formation interentreprises distancielle, 4 stagiaires à ce jour ; 3 jours, **09:00–12:30 et 13:30–17:00**, **21 heures**, cible pédagogique **60 % pratique / 40 % théorie**. Ce fichier est la **porte d'entrée du scénario de classe**. La source de vérité des créneaux/temps/IDs est **[TIMETABLE.json](TIMETABLE.json)**. Ne pas saisir d'horaire contradictoire dans les fiches : y référer les ID de blocs.

## Conduite de ce projet — décision du formateur [DECISION]
Nous ne faisons **pas** d'abord une série d'études du formateur puis un cours écrit plus tard. **Chaque étape est simultanément :** (1) une séquence de cours français utilisable devant les stagiaires, (2) une explication au formateur en persan, (3) un TP effectif en lab isolé, (4) des sorties et corrections vérifiées, (5) une mesure de temps et de ressources, (6) une modification de ce runbook et des créneaux après preuve. Les fiches sont **révisables** ; horodatage et historique Git remplacent la prétention à une conception linéaire.

Le premier point de départ en classe est **l'accueil à 09:00**, pas un audit d'infrastructure. L'audit/nettoyage de la VM actuelle s'effectue **avant la classe**, sans se compter comme un TP de stagiaire. **Le TP du cours commence avec Docker disponible** conformément aux prérequis officiels.

## Application de la conception simultanée — rappel 24/11/2026
[OBSERVED] Le formateur signale que les longues commandes d'essai sont copiées sans compréhension suffisante et demande lesquelles enseigner. Appliquer la décision du 23/11 ci-dessus : avant chaque manipulation expliquer brièvement en persan pourquoi, l'effet et les options utiles ; distinguer commande essentielle CLASS/TP, commandes de validation et PREP hors cours. Fournir les commandes complètes dans les fiches TP, ne pas exiger leur mémorisation ; distinguer ce que le formateur montre, dit, et ce que les stagiaires exécutent. Exploiter les résultats réels dans une trame française progressive. [PROPOSAL] Formaliser storyboard et fiches initiales par demi-journée validée, à confirmer ; ne pas produire les supports finaux avant preuves et contrôle qualité.

## Passage immédiat proposé à la conception J1-AM — 24/11/2026
[OBSERVED] Le formateur questionne l'accumulation d'installations et validations. Les critères fonctionnels essentiels J1-AM ont désormais des preuves ENV-01 ; CS-08f configuration rejouée. [PROPOSAL] Commencer le dossier de conception détaillée sans attendre une nouvelle répétition intégrale ; séparer les lacunes techniques restantes des blocages pédagogiques. Regrouper les contrôles redondants lors de la répétition ciblée, garder les statuts non prouvés ouverts, ne pas finaliser avant gates. [Dossier initial J1-AM](day-01/J1_AM_DESIGN_START.md). Anticiper dimensionnement et essais lourds avant 30/11. Aucun nouveau TP ou créneau ajouté.

## Conception détaillée : exigence du formateur 24/11/2026
[DECISION] Les courtes phrases françaises pendant les tests sont seulement des notes. En phase de conception de chaque demi-journée, fournir un scénario complet et précis selon [PROJECT_RULES](../PROJECT_RULES.md) : oral français intégral et naturel synchronisé par slide, compréhension technique en persan, gestes et visuels, questions/réponses, commandes expliquées, activités stagiaires, dépannage, transitions, timing, critères et répétition. Vérifier séparément maîtrise du formateur et succès du lab ; ne pas confondre copier-coller et aptitude à enseigner.

## Observation pédagogique J1-04/J1-08 — couches et registre (24/11/2026)
[OBSERVED] Sorties CS-07d/e : Pushed, Mounted from cloudshop-monolith, Layer already exists/Already exists ; quatre tags, digests consignés, push 3.785/1.543/2.733/2.134 s, pull monolithe avec cache 2.216 s. [PROPOSAL] Lors de la conception détaillée, exploiter ces extraits pour expliquer couches communes, montages côté registre, différence tag/digest, cache et stockage unique ; ne pas additionner quatre tailles affichées ni extrapoler un pull à froid. Support visuel et script oral français intégral synchronisé, préparation persane et question de prédiction ; pas de nouvelle durée décidée. Voir tests/CLOUDSHOP_ENV01.md.

## Observation pédagogique J1 — ressources (24/11/2026)
[OBSERVED] CS-09a : au repos, monolithe 15.19 MiB, Catalogue 16.3 MiB + Commandes 14.05 MiB = 30.35 MiB, registre 21.38 MiB ; volume registre 45.33 MB pour quatre tags. [PROPOSAL] Illustrer le coût des processus indépendants et la mutualisation des couches à partir des preuves, sans généraliser le ratio ni présenter un pic. Mesures distinctes du dimensionnement final ; ne pas ajouter un TP obligatoire ni modifier les horaires sans répétition. Voir journal.

## Observation pédagogique J1 — équivalence et coût d'un appel réseau (24/11/2026)
[OBSERVED] CS-08e : mêmes 7 résultats HTTP par architecture, commande P01 x2 = 5000 centimes, instances différentes en microservices, DNS interne résout la nouvelle IP après reconstruction. Mesures curl ponctuelles : 1.012 ms monolithe et 40.776 ms microservices sur la commande nominale, autres valeurs dans journal. [PROPOSAL] Montrer le contrat fonctionnel inchangé, la séparation des processus et l'appel HTTP additionnel ; ces deux durées ne constituent pas un benchmark ni une mesure isolée du coût réseau. Pas de modification de durée du cours. Intégrer aux ressources détaillées avec explication persane et script français synchronisé.

## Séparation obligatoire : préparation technique ≠ cours donné aux élèves
- **PREP — hors 21 h, sur notre VM de lab** : désinstaller un ancien K3s, installer Docker Engine, ajouter dépôts APT/GPG, installer k3d, vérifier ressources, préparer des images et un environnement de secours. Ces commandes d'administration ne figurent **PAS** dans le script prononcé devant les stagiaires, ni comme première manipulation du programme.
- **CLASS — 09:00 le 7 décembre** : saluer, annoncer les objectifs du matin, tour de table court, exemple concret monolithe/microservices, **deux schémas simples tracés ensemble dès 09:15**, puis une question orale, 12-factor, puis seulement Docker et plus tard création du cluster.
- Chaque commande envoyée au formateur dans le chat doit être explicitement étiquetée `[PREP]` ou `[CLASS/TP]` ; un log de sortie de paquet Debian ne doit jamais être présenté comme « le point de départ de la classe ».
- [Première fiche classe : monolithe/microservices](day-01/01_MONOLITHE_MICROSERVICES.md) avec français oral, manipulation initiale et correction.

## Source et état des promesses
- [SOURCE] Annexe 1 « Formation Kubernetes », version 08/09/2026, 5 pages (SRC-01). J1 = 15 sous-rubriques, J2 = 17, J3 = 12. **Toute la couverture est obligatoire**.
- [SOURCE] Guide formateur du 20/05/2025 (SRC-02) : prérequis transmis 7 jours avant, arrivée au moins 15 min en avance, présentation et tour de table en début de session, rythme en cycles courts théorie/TP, premier TP tôt, support numérique, QCM final.
- [SOURCE] Mail Matthias 23/11 (SRC-07) : interentreprises, programme et TP doivent correspondre ; 4 participants ; VM possibles.
- [PROPOSAL] Séquencement, outils, objectifs par demi-journée et minutes ci-dessous : **pas encore validés par une répétition**.
- [OBSERVED] Préflight technique VM le 23/11/2026 consigné séparément dans `tests/`, et **ne valide aucun TP pédagogique**.

## Objectifs annoncés au début de chaque demi-journée
| Créneau | Objectifs à lire aux stagiaires en français | Rubriques officielles |
|---|---|---|
| J1 matin, 09:00 | « À la fin de la matinée, vous saurez expliquer la différence entre monolithe et microservices, appliquer quelques principes des 12 facteurs, exécuter un conteneur et fabriquer une image Docker. » | J1-01..08 |
| J1 après-midi, 13:30 | « Cet après-midi, nous créerons un cluster Kubernetes de laboratoire, identifierons ses composants et déploierons une application sur plusieurs nœuds. Nous testerons son exposition et sa mise à l'échelle. » | J1-09..15 |
| J2 matin, 09:00 | « Nous allons manipuler les objets essentiels : Pods, Labels, ConfigMaps, Secrets, Services, Jobs, ReplicaSets et DaemonSets, à partir de fichiers YAML. » | J2-01..11 |
| J2 après-midi, 13:30 | « Nous allons centraliser des journaux, faire une mise à jour avec retour arrière, comparer blue/green et canary, puis déclencher un déploiement GitOps avec Argo CD. » | J2-12..17 |
| J3 matin, 09:00 | « Nous allons rendre des données persistantes, étudier les StatefulSets et installer une base de données ; ensuite nous introduirons logs, métriques et traces. » | J3-01..06 |
| J3 après-midi, 13:30 | « Nous allons déployer la collecte de logs et de métriques, découvrir la collecte de traces, visualiser les résultats avec Grafana, diagnostiquer un problème et terminer par le QCM. » | J3-07..12 |

## Ouverture de cours — scénario actif J1-AM-01 (brouillon 24/11)
[DRAFT] [Storyboard et maquettes](day-01/accueil/STORYBOARD.md), [script intégral français](day-01/accueil/SCRIPT_FR.md), [guide persan](day-01/accueil/GUIDE_FA.md), [repères apprenant](day-01/accueil/REPERE_APPRENANT.md). Trois slides, 09:00–09:03, 09:03–09:08, 09:08–09:15. Aucun TP ni commande technique. Accès, durée et maîtrise non validés. Maquettes provisoires non adaptées au SRC-03 avant inspection. Le texte ci-dessous est historique et remplacé pour la répétition par SCRIPT_FR.

## Ancienne ouverture de cours — notes provisoires
**09:00–09:03 — saluer, se présenter brièvement**
> « Bonjour à tous, bienvenue à cette formation Kubernetes. Je suis votre formateur. Pendant ces trois jours, nous allons construire et faire évoluer une petite application avec Docker et Kubernetes. »

**09:03–09:08 — attentes et repérage, tour de table très court**
> « Pour commencer, dites-moi en une phrase si vous avez déjà utilisé Linux, Docker ou Kubernetes, et ce que vous aimeriez savoir faire à la fin de la formation. »
> « Je vérifierai aussi que chacun peut accéder à son environnement de travaux pratiques. »

**09:08–09:15 — présenter les objectifs du matin et la méthode**
> « Ce matin, nous partons d'une application classique. Nous allons comprendre ce qui change avec les microservices, puis manipuler des images et des conteneurs Docker. Vous allez construire votre première image. »
> « Nous travaillerons toujours avec des cycles courts : une explication, une manipulation, un résultat à vérifier et une correction. Cet après-midi, nous créerons un cluster Kubernetes. »

*Formulation provisoire ; adapter le tour de table selon le niveau Digiforma, encore inconnu. Ne pas affirmer que la classe a déjà réussi un TP.*

## Fil rouge pédagogique
- [PROPOSAL] CloudShop, Catalogue et Commandes, deux variantes comparables ; [spécification J1-AM v0.1](../docs/architecture/CLOUDSHOP_J1_AM_SPEC.md) approuvée par le formateur ; [prototype CloudShop](../labs/cloudshop/README.md) prototype exécuté sur ENV-01 ; critères fonctionnels principaux observés, preuves détaillées et limites dans tests/CLOUDSHOP_ENV01.md. Pas de PASS pédagogique ni de répétition générale.
- L'évolution monolithe → services sert à illustrer l'architecture, **sans confondre un microservice avec un Pod**.
- Progression observable : image Docker → container → image personnelle → cluster k3d → Deployment/Service/replicas → config/secrets → mises à jour → GitOps → données persistantes → télémétrie/diagnostic.
- Un vrai cluster k3d à plusieurs nœuds est un ensemble de nœuds logiques K3s dans **une seule VM Docker**, et ne prouve pas la haute disponibilité de plusieurs hôtes physiques.

## Point de passage PREP → CLASS (observations du 23/11/2026)
- [OBSERVED] Sur ENV-01 (Debian 12), `docker ps` et `docker version` fonctionnent sans sudo ; Docker Client/Server **29.10.0**. `k3d version` = **5.9.0** (K3s default **1.35.5**), `kubectl` client **1.36.6**, téléchargement contrôlé par SHA-256. RAM 7.8 GiB / 7.3 GiB available au moment de la mesure.
- [OBSERVED] Aucun conteneur n'était en cours dans `docker ps`. **`hello-world`, création du cluster et tous les TP officiels restent à tester**. Détails [PREP tooling](../tests/PREP_DOCKER_K3D_TOOLING_ENV01_2026-11-23.md).
- [DECISION] La **préparation des outils** est suffisante pour **démarrer le déroulé pédagogique dès 09:00 simulé** ; ne plus proposer de commande APT/DPKG comme début de formation. Le premier pull/run est réservé au TP Docker dans la matinée.
- [PROPOSAL] Premier TP étudiant J1-AM-02 09:20–09:30 : comparer deux architectures d'une application de réservation. `TIMETABLE.json` v0.2 classe désormais ces 10 minutes comme **pratique effective** (en théorie 15 minutes dans le bloc J1-AM-02). Le ratio contractuel se vérifie à l'échelle des 21 h ; aucune répartition artificielle par demi-journée.
- [NEXT] **Scénario réel en classe : 09:00–09:15 accueil et objectifs**, puis J1-AM-02. En cas de décalage de temps ou de besoin des stagiaires, réviser sans perdre la traçabilité des 44 IDs.

## Révision de la première séquence — retenue après retour du formateur (23/11/2026)
- [DECISION] Le démonstrateur Python/HTTP de J1-AM-02 a été **rejeté** comme trop complexe : il ajoutait du code, des ports et des erreurs techniques avant la compréhension de la notion. Ne **pas** le distribuer ni demander au formateur de l'apprendre ; il reste dans le dépôt uniquement comme historique écarté.
- [PROPOSAL] J1-AM-02 **09:15–09:25, 10 minutes** : exemple familier de réservation, deux dessins progressivement à l'écran par le formateur, **une question guidée**, et une conclusion. Aucun terminal, code ou tâche autonome. [Nouvelle fiche simplifiée](day-01/01_MONOLITHE_MICROSERVICES.md).
- [PROPOSAL] Séquence suivante J1-AM-03 **09:25–10:00** : principes 12-factor sans déployer d'un coup douze définitions ; premier terminal Docker prévu vers **10:00** avec une image et un résultat observable.
- [DECISION] L'enseignement pratique n'est pas synonyme d'une commande dès la première minute. La priorité est une seule idée assimilable, reliée à une observation familière, puis des manipulations courtes au moment opportun.
- [OPEN] Tous les horaires sont des hypothèses à corriger après simulation réelle. Les 44 sous-rubriques officielles restent couvertes dans le plan ; pas de compte à rendre de `126/84` minutes par demi-journée.

## Pilotage temporel
La source éditable est `teaching/TIMETABLE.json` (33 blocs, 6 demi-journées). **Budget initial révisable** : 1260 min en tout, dont actuellement 761 min affectées provisoirement aux activités pratiques et 499 min aux explications/débrief. **Aucune durée n'est mesurée.** L'objectif contractuel 60 % pratique / 40 % théorie reste global et sera évalué après les répétitions réelles. Les horaires sont ajustés selon la compréhension, pas pour imposer un ratio par bloc ; pauses, transitions, difficultés et QCM restent à recalibrer.

Pour chaque bloc, suivre : durée prévue → durée réelle (installation, TP, diagnostic, correction) → écart → décision garder/fusionner/simplifier/préparer à l'avance/échelonner. Préserver tous les IDs officiels, même quand la méthode change de TP à démonstration justifiée.

Règles de révision :
1. Modifier les horaires **dans le JSON**, et non dans une copie de table.
2. Vérifier avec `python3 tools/check_timetable.py` depuis la racine du dépôt.
3. Laisser `actual_*` à `null` tant qu'une répétition chronométrée n'a pas eu lieu.
4. Ne passer un TP à `EXECUTED_PASS` que si la preuve horodatée est dans `tests/`.
5. Mettre à jour couverture, fiche d'exercice, notes instructeur, puis `HANDOFF.md`. Les observations de lab et l'efficacité pédagogique pourront imposer des révisions nombreuses.
6. Si une séquence dépasse sa durée, noter son coût avant de sacrifier une rubrique officielle ; utiliser un environnement préprovisionné de secours et des supports déjà téléchargés quand cela sauve la durée pédagogique.

## Fiches dérivées
- [Début du Jour 1 / TP0](day-01/00_OUVERTURE_TP0.md) — à faire évoluer avec les essais.
- [Plan des labs Jour 1](../labs/day-01/PLAN.md)
- [Plan des labs Jour 2](../labs/day-02/PLAN.md)
- [Plan des labs Jour 3](../labs/day-03/PLAN.md)
- [Matrice de couverture officielle](../docs/requirements/SYLLABUS_COVERAGE.md)
- [Tests et preuves](../tests/TEST_STRATEGY.md)
- [Dernier état](../HANDOFF.md)

## Mise au point sur la VM de conception
[OBSERVED/USER-STATED] ENV-01 est un lab jetable avec backup déclaré disponible, K3s mono-nœud actuellement actif, **Docker et k3d absents**. Le formateur autorise la réaffectation du lab pour k3d. Étape technique suivante : désinstaller **K3s du lab seulement**, en sachant que le script détruit les données locales du cluster ; ensuite installer Docker depuis les paquets officiels, puis k3d, vérifier les versions, créer un cluster multi-nœud. Ce nettoyage est **préparation d'environnement**, pas une section facturée comme cours aux apprenants.

## Conception active J1-AM-02 (24/11)
[DRAFT] [Architecture : storyboard](day-01/architecture/STORYBOARD.md), [script FR](day-01/architecture/SCRIPT_FR.md), [guide FA](day-01/architecture/GUIDE_FA.md), [repères](day-01/architecture/REPERE_APPRENANT.md), [correction](day-01/architecture/CORRECTION_FR.md). S04–S08, 09:15–09:30, sans terminal. Preuves CS-05/06/08e, limites explicites, pas de durée mesurée. [DECISION] [Formats et cockpit](../docs/pedagogy/DELIVERY_ARCHITECTURE.md) approuvés. J1-AM-03 à concevoir ensuite.

## Revue visuelle prioritaire — 24/11
[OBSERVED] Le formateur refuse les maquettes v0.1, trop textuelles. [DRAFT] S01–S08 v0.2 refondues avec pictogrammes concrets et scènes CloudShop ; [design renforcé](../docs/pedagogy/VISUAL_DESIGN_SYSTEM.md). Ne pas poursuivre J1-AM-03 avant acceptation de cet échantillon. Aucun changement de contenu technique, script ou temps ; modèle officiel reste à inspecter.

## J1-AM-03 — conception active (24/11)
[DECISION] Accord de poursuite malgré réserves visuelles sur S01–S08. [DRAFT] [Storyboard](day-01/factors/STORYBOARD.md), [script FR](day-01/factors/SCRIPT_FR.md), [guide FA](day-01/factors/GUIDE_FA.md), [repères](day-01/factors/REPERE_APPRENANT.md), [correction](day-01/factors/CORRECTION_FR.md). 7 slides S09–S15, 20 min facteurs et 10 min extraction. Pas de terminal. Temps/gates non validés. Suite J1-AM-04.

## J1-AM-04 — conception active
[DRAFT] [Storyboard](day-01/docker/STORYBOARD.md), [script FR](day-01/docker/SCRIPT_FR.md), [guide FA](day-01/docker/GUIDE_FA.md), [TP](day-01/docker/TP_FR.md), [correction](day-01/docker/CORRECTION_FR.md), [PREP](day-01/docker/PREP_LAB.md). 10:00–10:45, 9 min théorie / 36 min TP ; preuve de distribution sur VM neuve, accès et CS-02 à compléter, aucune réussite nouvelle. Laisser monolithe en marche pour J1-AM-05.

## J1-AM-05 — conception active
[DRAFT] [Storyboard](day-01/microservices/STORYBOARD.md), [script](day-01/microservices/SCRIPT_FR.md), [guide](day-01/microservices/GUIDE_FA.md), [TP](day-01/microservices/TP_FR.md), [corrigé](day-01/microservices/CORRECTION_FR.md), [PREP](day-01/microservices/PREP_LAB.md). 6 théorie/54 pratique, S22–S28. Pas de nouvelle preuve ni de temps mesuré. Suite registres.

## J1-AM-06 — conception active
[DRAFT] [Storyboard](day-01/registries/STORYBOARD.md), [script](day-01/registries/SCRIPT_FR.md), [guide](day-01/registries/GUIDE_FA.md), [TP](day-01/registries/TP_FR.md), [corrigé](day-01/registries/CORRECTION_FR.md), [PREP](day-01/registries/PREP_LAB.md). S29–S34, 4 théorie/41 pratique, CS-07 réutilisé. Pas de test nouveau. J1-AM brouillon complet ; priorité essais Kubernetes et dimensionnement, répétition ciblée et modèle officiel ouverts.


[DECISION formateur 27/11/2026] Le formateur choisit le snapshot fournisseur par Pascal sur la VM maître ENV-03 dans son état actuel DAAS_GOLDEN_RESET_PASS. Demander maintenant le snapshot uniquement, sans création des clones stagiaires. Courriel français rédigé, non envoyé par assistant ; échange téléphonique antérieur déclaré par formateur. Attendre confirmation effective du snapshot et possibilité de restauration avant répétition modifiant la VM. Pendant ce temps, poursuivre conception détaillée J1-PM-01 puis J2/J3 et finaliser les six ressources. Après conception complète, le formateur réalise personnellement la répétition intégrale J1 à J3 sur ENV-03 ; enregistrer résultats, durées, corrections et artefacts dans GitHub avant restore. Après validation explicite du formateur, demander à Pascal restauration du snapshot, vérifier l'état initial et réappliquer uniquement les corrections/compléments validés nécessaires au pack final avant autorisation des clones stagiaires. Ne pas demander de clonage anticipé. Snapshot non encore confirmé ni restore testé. Checkpoint invité reste fallback, non exécuté ; ENV-01 préservé.


J1-PM-01 — [DRAFT 27/11/2026] S35–S39 (20 min, 15 théorie + 5 manipulation Docker lecture seule prévue) : storyboard, script FR intégral par slide, guide FA, TP apprenant, correction privée, PREP_LAB ; cinq SVG originaux éditables et aperçu HTML autonome. PDF local 5 pages 16:9 rendu à partir de SVG dont les blobs Git correspondent exactement : S35 410ba93aa249c7fa8f221e15ce44eb6b8f5e75a0, S36 fc73b05b41b50e4c34982a1cc2cec7960dbfd6e7, S37 1a8e71c7df7bfd66865b461e310427cc500d0ebb, S38 82a140aaac945ba3ea9974264086339321d1088f, S39 ee289283a622fc78067f1beebbca694b74afc7d0. Planche de cinq slides inspectée après correction espacement/flèches ; maquettes conceptuelles, pas captures réelles. Visuel final SRC-03, approbation formateur, maîtrise FR, temps réels et replay non validés. Aucune commande exécutée sur VM. J1-PM-01 se termine sur lecture état Docker, pas création cluster. Les IDs J1-09/10 sont introduits, pas entièrement couverts. 230/1260 min de contenu planifié conçu en brouillon (J1-AM 210 + J1-PM 20), pas de durée réelle ni ratio mesuré.
[OPEN consolidation J1-AM→PM] Les fiches historiques du matin attendent ~/cloudshop, build de tags neufs et registre local TLS/auth préconfiguré ; master DaaS actuel contient ~/cloudshop-lab/labs/cloudshop, quatre images préconstruites, zéro conteneur/volume. Adapter les fiches et procédure PREP/CLASS (ne pas écraser tags de référence, préserver but build/pull/registre et auth sans fuite) avant répétition intégrale, sans mutation du master avant confirmation snapshot. Les nodes k3d sont sur une seule VM ; rubrique plusieurs machines J1-12 : limite explicitée, vraie démo multi-VM éventuelle non prouvée, couverture à contrôler. Pas de modification TIMETABLE, aucun nouveau PASS.
[NEXT] J1-PM-02, 13:50–14:35 (45 min), à partir de S40 : création cluster k3d avec 1 server/2 agents, kubeconfig dédié, validation nodes et composants système, préserver conteneurs/images du matin ; produire six ressources sur preuves ENV-01/03. En parallèle attendre confirmation snapshot Pascal ; aucun changement VM ni clone étudiant maintenant.


[DECISION formateur — 27/11/2026] Rejet de la qualité graphique des maquettes S35–S39 initiales et des longues commandes CLI avec arguments sur les slides. Le formateur approuve explicitement la direction visuelle du nouvel exemple image « Pourquoi Kubernetes ? » (illustrations reconnaissables, serveurs, conteneurs, opérateur, états souhaité/réel, flux, hiérarchie typographique). Cette approbation concerne la direction artistique, non l'exactitude de l'image ni l'ensemble des supports. Ne pas utiliser l'image raster comme slide finale : recomposer en éléments éditables autant que possible, conserver le modèle officiel SRC-03 après inspection. Corriger le nombre incohérent d'instances dans l'exemple avant/après, conserver la même topologie ou expliciter le changement ; dire que Kubernetes cherche à rapprocher l'état réel de l'état souhaité sous conditions, sans garantir réparation ou placement sur trois nodes. Une idée dominante par slide, pas de grille de texte systématique. CLASS : privilégier commandes courtes et progressives (ex. docker ps ; éviter --format et filtres longs sans objectif pédagogique), expliquer chaque option indispensable. Mettre les commandes de sécurité/configuration longues dans des fichiers de lab documentés ou fiches de référence, sans masquer les concepts que les stagiaires doivent maîtriser. PREP distinct de CLASS. Réviser S35–S39 et synchroniser storyboard, script FR, guide FA, TP et correction avant J1-PM-02 ; appliquer rétroactivement la règle lors de la consolidation J1-AM et à toutes les séquences suivantes. Aucun changement de VM, aucun PASS nouveau. Gate de revue visuelle et répétition maintenu.


[DRAFT v0.3 — 27/11/2026] S35–S39 redessinées à partir de la direction artistique approuvée : illustrations originales, pictogrammes natifs, topologie cohérente à deux machines S35/S37, 3→2→3 instances et convergence conditionnelle. S39 CLASS = `docker ps` uniquement ; l'apprenant repère IMAGE/STATUS/NAMES. Script FR, guide FA, TP, correction et PREP synchronisés et relus. Source active unique [build-v03.py](assets/j1-pm-01/build-v03.py), commit a85e831f6e84b706f6500adfe3cef3dd4d7f0c89, blob 99b60871ad1cbdec4794ddd61a727c78905377fb identique au générateur exécuté localement (python-pptx 1.0.2). Exports de travail livrés dans le chat : PPTX 5 slides 16:9 entièrement natifs (aucune image raster), PDF 5 pages issu du PPTX, HTML/SVG autonomes générés par la même source ; binaires non stockés dans Git, reproductibles depuis le générateur. Rendu LibreOffice de chaque page inspecté, retour à la ligne S36 et taille des instances corrigés puis nouveau rendu vérifié. Les SVG et preview.html v0.2 historiques dans ce dossier ne sont plus les sources actives. Modèle officiel SRC-03 non appliqué, vérification PowerPoint Windows, acceptation finale, répétition et chronométrage ouverts ; aucun PASS pédagogique ou technique nouveau. 230/1260 min conçues en brouillon, aucun changement VM. Prochaine unité J1-PM-02 S40, création cluster k3d ; privilégier commandes CLASS courtes via fichier de configuration documenté, sans masquer les notions essentielles. Snapshot Pascal toujours en attente.


[DRAFT 27/11/2026] J1-PM-02 S40–S46, 13:50–14:35, 15 min théorie / 30 min TP prévues. Six ressources dans teaching/day-01/cluster (storyboard, oral FR, guide FA, TP, correction, PREP). Config k3d v1alpha5 et préflight lecture seule dans labs/day-01/cluster ; hashes 545009d1099966e7dbef079ac7cfa9f46ad43ce0 et bd10341d89ed7a62185bb1dc763b41243198f89d. Configuration reproduit paramètres CLI historiques, champs vérifiés documentation officielle v5.9.0 et schema.json du tag v5.9.0. Commande CLASS `k3d cluster create --config cluster.yaml`, kubeconfig dédié avec noclobber et mode privé, contexte et endpoint vérifiés avant `kubectl get nodes`, `kubectl get pods -n kube-system`. Conservation conteneurs Docker AM ; cluster maintenu jusqu'à J3. Nouveau chemin config + préflight PREPARED, pas EXECUTED_PASS ; preuves précédentes K3D-01 et ENV03-04 CLI seulement. Le lot 18 fichiers actuel ne contient pas les deux nouveaux fichiers ; distribution finale à intégrer. Pas de mutation VM. S40–S46 PPTX natif éditable, 0 image raster, PDF et HTML 7 pages/slides 16:9, rendu LibreOffice inspecté et pictogrammes corrigés ; générateur teaching/assets/j1-pm-02/build.py commit 344c55fa8263438791f09246067e8a8f3aa30bca blob 9bdb483fef6439aac3b1201c866a11a2c09f1af4, identique au source exécuté localement, base S35–S39 v0.3 épinglée. Exports de travail dans chat, pas binaires Git. Modèle officiel SRC-03, ouverture Windows et approbation finale encore ouverts. 275/1260 min conçues en brouillon, J1-PM 65/210 min. Temps réels, ratio, maîtrise et exécution complète non validés.
**NEXT unique : conception détaillée J1-PM-03 à partir de S47 (14:35–15:05), architecture control plane/nodes et cycle requête kubectl, garder cluster prévu de J1-PM-02 ; snapshot Pascal en attente, aucune mutation VM.**
