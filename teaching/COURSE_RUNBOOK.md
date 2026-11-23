# Ambient IT — Kubernetes (7–9 décembre 2026) — RUNBOOK VIVANT

**Version de conception 0.1 — 23/11/2026 — [PROPOSAL], en évolution, non répétée en conditions réelles.**
Formation interentreprises distancielle, 4 stagiaires à ce jour ; 3 jours, **09:00–12:30 et 13:30–17:00**, **21 heures**, cible pédagogique **60 % pratique / 40 % théorie**. Ce fichier est la **porte d'entrée du scénario de classe**. La source de vérité des créneaux/temps/IDs est **[TIMETABLE.json](TIMETABLE.json)**. Ne pas saisir d'horaire contradictoire dans les fiches : y référer les ID de blocs.

## Conduite de ce projet — décision du formateur [DECISION]
Nous ne faisons **pas** d'abord une série d'études du formateur puis un cours écrit plus tard. **Chaque étape est simultanément :** (1) une séquence de cours français utilisable devant les stagiaires, (2) une explication au formateur en persan, (3) un TP effectif en lab isolé, (4) des sorties et corrections vérifiées, (5) une mesure de temps et de ressources, (6) une modification de ce runbook et des créneaux après preuve. Les fiches sont **révisables** ; horodatage et historique Git remplacent la prétention à une conception linéaire.

Le premier point de départ en classe est **l'accueil à 09:00**, pas un audit d'infrastructure. L'audit/nettoyage de la VM actuelle s'effectue **avant la classe**, sans se compter comme un TP de stagiaire. **Le TP du cours commence avec Docker disponible** conformément aux prérequis officiels.

## Séparation obligatoire : préparation technique ≠ cours donné aux élèves
- **PREP — hors 21 h, sur notre VM de lab** : désinstaller un ancien K3s, installer Docker Engine, ajouter dépôts APT/GPG, installer k3d, vérifier ressources, préparer des images et un environnement de secours. Ces commandes d'administration ne figurent **PAS** dans le script prononcé devant les stagiaires, ni comme première manipulation du programme.
- **CLASS — 09:00 le 7 décembre** : saluer, annoncer les objectifs du matin, tour de table court, exemple concret monolithe/microservices, **démonstration guidée + manipulation ensemble de deux architectures dès 09:19**, puis analyse des résultats observés, 12-factor, puis seulement Docker et plus tard création du cluster.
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

## Ouverture de cours — script oral simple et exploitable, 09:00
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
- [PROPOSAL] Une petite application HTTP fictive de réservation avec responsabilités séparables (catalogue, réservation, statut), **code et image encore non sélectionnés**.
- L'évolution monolithe → services sert à illustrer l'architecture, **sans confondre un microservice avec un Pod**.
- Progression observable : image Docker → container → image personnelle → cluster k3d → Deployment/Service/replicas → config/secrets → mises à jour → GitOps → données persistantes → télémétrie/diagnostic.
- Un vrai cluster k3d à plusieurs nœuds est un ensemble de nœuds logiques K3s dans **une seule VM Docker**, et ne prouve pas la haute disponibilité de plusieurs hôtes physiques.

## Point de passage PREP → CLASS (observations du 23/11/2026)
- [OBSERVED] Sur ENV-01 (Debian 12), `docker ps` et `docker version` fonctionnent sans sudo ; Docker Client/Server **29.10.0**. `k3d version` = **5.9.0** (K3s default **1.35.5**), `kubectl` client **1.36.6**, téléchargement contrôlé par SHA-256. RAM 7.8 GiB / 7.3 GiB available au moment de la mesure.
- [OBSERVED] Aucun conteneur n'était en cours dans `docker ps`. **`hello-world`, création du cluster et tous les TP officiels restent à tester**. Détails [PREP tooling](../tests/PREP_DOCKER_K3D_TOOLING_ENV01_2026-11-23.md).
- [DECISION] La **préparation des outils** est suffisante pour **démarrer le déroulé pédagogique dès 09:00 simulé** ; ne plus proposer de commande APT/DPKG comme début de formation. Le premier pull/run est réservé au TP Docker dans la matinée.
- [PROPOSAL] Premier TP étudiant J1-AM-02 09:20–09:30 : comparer deux architectures d'une application de réservation. `TIMETABLE.json` v0.2 classe désormais ces 10 minutes comme **pratique effective** (en théorie 15 minutes dans le bloc J1-AM-02). Le ratio contractuel se vérifie à l'échelle des 21 h ; aucune répartition artificielle par demi-journée.
- [NEXT] **Scénario réel en classe : 09:00–09:15 accueil et objectifs**, puis J1-AM-02. En cas de décalage de temps ou de besoin des stagiaires, réviser sans perdre la traçabilité des 44 IDs.

## Révision pédagogique de la première séquence — 23/11/2026 [DECISION]
- La première séquence **J1-AM-02 ne commence pas par une consigne autonome à dessiner**. L'enseignant présente 4 minutes un problème réel, fait lancer **avec lui** deux variantes Python préécrites, fait constater l'arrêt d'un service et ses effets, puis construit l'explication à partir de l'observation (aucun code à écrire par le stagiaire).
- Périmètre officiel : J1-01 « Application monolithique versus Micro-services ». Le cas de réservation est notre **choix pédagogique**, non une application prescrite par Ambient IT.
- Fiche complète avec paroles exactes en français, commandes, résultats attendus et réponses : [Monolithe / microservices](day-01/01_MONOLITHE_MICROSERVICES.md). Exemple exécutable : [demo.py](day-01/demo-architecture/demo.py).
- Le programme Python ne demande pas de connaissance Docker préalable. C'est un outil de visualisation, **pas** un TP de programmation Python ni une preuve de déploiement cloud.
- **Préparation préalable** : s'assurer de la présence de Python3 et distribuer le fichier aux élèves par supports de cours. Sur VM ENV-01, la démo reste à rejouer : le test dans l'environnement isolé de l'assistant n'est pas une validation sur ENV-01.
- Réviser librement le temps des séquences selon l'essai réel. `TIMETABLE.json` v0.3 répertorie 14 min d'explications / 11 min de manipulation guidée en J1-AM-02, **sans prétendre à des minutes mesurées**. L'objectif officiel 60 % pratique / 40 % théorie est global, et ne justifie pas de forcer chaque demi-journée à 126/84.

## Pilotage temporel
La source éditable est `teaching/TIMETABLE.json` (33 blocs, 6 demi-journées). **Budget initial révisable** : 1260 min en tout, dont actuellement 757 min affectées à des activités pratiques (y compris manipulations accompagnées) et 503 min d'explication/débrief. **Ce ne sont pas des durées mesurées.** L'objectif contractuel 60 % pratique / 40 % théorie reste global et sera évalué après les répétitions réelles. Une démonstration passive ne vaut pas un TP de manipulation ; pauses, transitions, difficultés et QCM restent à recalibrer.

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
