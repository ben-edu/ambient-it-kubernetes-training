# HANDOFF — état courant / prochaine micro-action

## État courant prioritaire — 24/11/2026
[DECISION] Stratégie CloudShop approuvée : six ressources obligatoires, visuels théorie ET TP, conception par demi-journée. Voir [stratégie](docs/pedagogy/STRATEGY.md), [design](docs/pedagogy/VISUAL_DESIGN_SYSTEM.md), [ADR](docs/decisions/ADR-0002-pedagogical-strategy.md). Les notes plus anciennes incompatibles sont historiques ; réservation et demo.py exclus. J1-01..03 théorie visuelle puis J1-04..08 TP Docker intégré ; création cluster l'après-midi.
[OBSERVED historique] ENV-01 Docker/k3d/kubectl disponibles selon preuves 23/11 ; aucun cluster ni TP officiel validé. Quatre étudiants, cible 4+1 VM non dimensionnée/attribuée définitivement. Aucun changement VM ici.
[OPEN] Registre, accès, tests/mesures J3, dimensionnement, modèle officiel à inspecter, timing et pauses.
[DECISION 24/11] Spécification fonctionnelle et architecture J1-AM v0.1 approuvée par le formateur : [CloudShop](docs/architecture/CLOUDSHOP_J1_AM_SPEC.md). Deux responsabilités Catalogue/Commandes, UI identique, dépendance HTTP, configuration, changement ciblé, panne et 10 critères de test attendus. [PROPOSAL] Prototype [CloudShop](labs/cloudshop/README.md) PREPARED (code, Dockerfiles, protocole), non exécuté ; [journal](tests/CLOUDSHOP_ENV01.md). Runtime Python standard, base Python verrouillée par digest observé (voir protocole). [OBSERVED 24/11 00:42:47] PREP-00 : Debian 12, 2 vCPU, RAM disponible 7.3/7.8 GiB, / 90 G libres, Docker 29.10.0, aucun conteneur, hello-world seul, git/curl présents ; 127.0.0.1:18080 occupé, 18081 libre selon ss. PREP-00 EXECUTED_FAIL (collision port), aucun test CS exécuté.
[OBSERVED] PREP-00a : listener 127.0.0.1:18080 = python3 PID 44979 fd 3, script non identifié. [OBSERVED] PREP-00b confirme l'ancien démonstrateur `demo.py _serve monolith` (PID 44979, PPID 1), distinct de CloudShop. [OBSERVED 24/11] PREP-00c : arrêt ciblé effectué, `ps` et `ss` ne montrent que leurs en-têtes ; PID absent, ports 18080/18081 libres. PREP-00 EXECUTED_PASS après correction (échec initial historisé dans journal), aucun CS exécuté. [OBSERVED] PREP-01a EXECUTED_FAIL : HTTPS demande un nom d'utilisateur, invites désactivées. [OBSERVED] PREP-01b EXECUTED_PASS accès lecture SSH, ls-remote main = 6b63263685a4d5b71d9648dea050201c4b7690b0 ; empreinte hôte ED25519 conforme à la documentation officielle. Restriction écriture prévue non testée. [OBSERVED] PREP-01c EXECUTED_PASS : checkout ENV-01 `5597a3c5ebdeec0bd7b7c2c45fbb5dd852fb211b`, arbre propre, app et trois Dockerfiles présents. [OBSERVED] PREP-01d EXECUTED_PASS : pull public Python 11.568 s, amd64, 188 MB disk / 47.9 MB content, / 90 G libres ; digest verrouillé dans protocole. [OBSERVED] PREP-01e EXECUTED_PASS avec avertissement InvalidDefaultArgInFrom : image monolithe 1.0 construite, real 21.071 s, 185 MB disk / 45.3 MB content, amd64, User=10001:10001. [DECISION] Défaut BASE_IMAGE épinglé dans les trois Dockerfiles ; correction non testée. [OBSERVED] PREP-01f EXECUTED_PASS : fast-forward 5597a3c..1d50e72, HEAD 1d50e727042d163f565ae48fb4b638d0ddfdc0ab, arbre propre, défaut BASE_IMAGE épinglé confirmé dans les trois Dockerfiles. [OBSERVED] PREP-01g : nouvelle image ID 60d4bfb40756, pre-fix c53d1e75f285 conservée, User=10001:10001, 185 MB disk / 45.3 MB content. Sortie build/temps absents, absence avertissement REVALIDATION_REQUIRED au replay. [OBSERVED] CS-01a EXECUTED_PASS : monolithe lancé ID 508fba4b6736, docker run real 1.177 s, health/produits/commande HTTP 200, 3 produits, P01 x 2 = 5000 centimes, version 1.0. CS-01 global PREPARED (UI et distribution). [OBSERVED] CS-01b : après échec SSH 22, tunnel depuis Windows sur port 2282 confirmé : TcpTestSucceeded=True, curl /health HTTP 200, CloudShop Python/3.12.16 (24/11 07:57:47 GMT). CS-10 transport monolithe validé partiellement. [OBSERVED] CS-01b tentative navigateur en échec : /?utm_source=chatgpt.com retourne Route inconnue. Cause identifiée dans code (comparaison de chemin avec query string), tunnel fonctionnel ; aucun changement VPN. [DECISION] Correctif route_path commun rédigé, non exécuté. [OBSERVED — déclaration utilisateur] URL nue affiche la boutique ; Clavier x2 sélectionné et Commander cliqué, résultat de commande non communiqué. [OBSERVED] CS-01b EXECUTED_PASS sur URL nue : capture confirme Clavier x2 50 EUR, Catalogue/Commandes même instance 508fba4b6736, version 1.0 ; ps Up 18 min, CPU 0.01 %, RAM 15.66 MiB, PIDS 1, logs POST 200 et GET / 200. Échantillon ponctuel, capture décrite dans journal (binaire non archivé). [OBSERVED] CS-01c EXECUTED_PASS (build uniquement) : ROUTE_FIX_PRESENT, candidat ID 7d02baff8247, real 11.208 s, amd64, User=10001:10001, aucun avertissement dans sortie. [OBSERVED] CS-01d EXECUTED_PASS : 6/6 HTTP candidat instance 057b433f9b8f ; route avec query 200 HTML, santé/produits 200, inconnue 404 attendue, commande P01 x2 5000 centimes 200. Durée run non fournie. [OBSERVED] CS-01e promotion HTTP réussie : 560ffe69779f running sur 18080, image 7d02baff8247, GET avec query 200 HTML, commande 5000 centimes 200 ; candidat 057b433f9b8f actif sur 18082, ancien 508fba4b6736 renommé et Exited (137), cause non confirmée. [OBSERVED — déclaration utilisateur] CS-01f/CS-02 conformes aux attentes, sorties absentes ; REVALIDATION_REQUIRED pour clôture probante et mesures (stop/start, exit/OOM, ID, UI). Ne pas inventer. [OBSERVED] CS-03a inspect des images réussi : Catalogue ae52b6767306, 185324152 octets ; Commandes 071ef0b65449, 185330867 octets ; amd64, User=10001:10001 pour les deux. Temps/avertissements de build non fournis. [OBSERVED] CS-03b EXECUTED_PASS : bridge cloudshop-lab, Catalogue 39b4ad91ef5a sur 18081, Commandes dd9d0c0ee7b8 sans port publié, DNS et health interne OK, POST 200 P01 x2 5000 centimes via deux instances ; monolithe 560ffe69779f actif même ID, candidat 18082 actif. [OBSERVED] CS-03c captures : navigateur B 28081 affiche boutique microservices, Catalogue 39b4ad91ef5a, aucune réponse Commandes encore ; A 28080 ERR_CONNECTION_REFUSED, cause inconnue. [OBSERVED — déclaration utilisateur] Tunnel 28080 fermé puis rétabli ; deux boutiques accessibles. CS-03c preuves A/B invalides/query, POST interne, stats et capture commande B encore ouvertes, REVALIDATION_REQUIRED au replay. [OBSERVED] CS-04 : Catalogue d0d399b4fa44 running, ancien 39b4ad91ef5a exited, même image ae52b6767306 ; Commandes dd9d0c0ee7b8 inchangé et running ; /info shop_message=Formation Kubernetes. Critères configuration/image/instances validés, POST après changement et capture/mesures non fournis. [OBSERVED] CS-04 réponse métier après config P01 x2 5000 centimes, Commandes 1.0 dd9d0c0ee7b8, statut HTTP non imprimé. Critères techniques CS-04 EXECUTED_PASS ; capture UI/mesures à relever au replay. [OBSERVED] CS-05a images 1.0 (071ef0b65449) et 1.1 (c1fdccc8708d) présentes, 185 MB disk/45.3 MB content chacune ; temps build et VERSION non fournis. [OBSERVED] CS-05a version interne 1.1 confirmée par cat /app/VERSION. **NEXT unique : CS-05b précontrôle et remplacement contrôlé de Commandes uniquement, conserver 1.0 arrêté ; vérifier Catalogue inchangé et POST 200 version 1.1, message et total.** Pas de garantie zéro interruption. [DECISION formateur 24/11] Script oral français intégral et conception détaillée par séquence/slide en phase de conception, préparation persane, actions synchronisées et double gate technique/maîtrise du formateur ; voir PROJECT_RULES et critères d'acceptation. Phrases courtes du chat non livrables. [OBSERVED] Demande du formateur : comprendre plutôt que copier-coller ; appliquer conception simultanée déjà décidée, PREP vs vérification vs CLASS/TP, explication persane et trame française. Proposition de fiche/storyboard initial par bloc validé à confirmer, pas de PPTX final prématuré. Commandes README ; garder monolithe et sauvegardes, aucun rm. PREP (développement, correctifs, mesures, validation) hors classe ; CLASS utilise artefacts préparés et manipulations pertinentes Docker/Kubernetes, pas de programmation Python. Voir [protocole](labs/cloudshop/README.md) et journal ; ne pas stopper avant preuve UI. Aucun CS complet validé. Puis micro-tests avec preuves et mesures. Pas de PPTX avant tests ; anticiper essais lourds avant 30/11. Sources ChatGPT : handoff/PROJECT_ENTRYPOINT.md, WORKFLOW.md, PEDAGOGICAL_REFERENCE.md.

**Date de capture : 2026-11-23.** Point d'entrée pour un nouveau fil ChatGPT Project ou une nouvelle session.

## Mission et mandat
- Ambient IT : formation **Kubernetes**, en **interentreprises distanciel**, 7, 8, 9 décembre 2026, **09:00–12:30 / 13:30–17:00**, total **21 h**.
- **4 stagiaires** actuellement, maximum quatre pour l'instant, d'après Matthias (23/11).
- Positionnement apprenant : questionnaires non reçus au 23/11 ; Matthias les a relancés.
- Ambient IT **peut fournir des VM** ; l'équipe demande nombre et configuration.
- Contraintes réseau : « il ne devrait pas y avoir de problème » selon Matthias, **pas** une validation technique du SSH, de la résolution DNS, des ports ou du routage.
- Échanges **40 % théorie / 60 % pratique**, toutes les rubriques de l'annexe sont à couvrir. Ne pas rediscuter la suppression du syllabus.
- **Prix de référence : 500 € HT/jour, 1 500 € HT pour 3 jours** ; document DocuSign reçu 20/11. **Signature non vérifiée**.
- Le formateur veut **préparer et exécuter lui-même tous les labs**, consigner les erreurs, mesurer les ressources, puis seulement définir la demande officielle de VM.
- Le formateur préfère une pédagogie par **alternance rapide de théorie et TP**.
- Requête lab cible : **4 VM stagiaires + 1 VM formateur** ; alternative k3d ou hôte de virtualisation Proxmox **à évaluer**, pas à commander automatiquement.

## Environnements déjà disponibles — ne pas confondre avec production
1. Une **VM K3s isolée dédiée lab**, observée :
   - Debian 12 (bookworm), 1 nœud control-plane Ready ;
   - K3s **v1.36.3+k3s1** au moment du relevé ;
   - **2 vCPU ; 7,8 GiB RAM** ; 5,6 GiB available à l'instant ; / 97 GB total, **87 GB libres** ;
   - Kubernetes default StorageClass **local-path** (Rancher), reclaim Delete, WaitForFirstConsumer ; expansion désactivée ;
   - Argo CD (composants visibles dans namespace argocd), Traefik, CoreDNS, metrics-server, demos dans liste Pods ;
   - faits **observés seulement** : ne pas conclure à leur capacité, performance ou sécurité.
2. Une **autre VM distincte pour Argo CD**, déclarée par le formateur ; sa topologie, son intégration et ses ressources sont **inconnues**.
3. Production : **hors périmètre**. Ne jamais réutiliser un accès admin réel ni exposer HAProxy/Harbor/Jenkins personnels sans décision explicite.

## État du travail
- DONE : lecture de l'annexe officielle datée 08/09/2026, du guide formateur, de la commande/contrat et des emails.
- DONE : synthèse des obligations et carte de couverture à ce commit.
- NOT DONE : tests effectifs jour 1/2/3, génération de supports, mesures de capacité, provisioning de VM Ambient IT.
- NOT CONFIRMED : signature de DocuSign ; réponse envoyée après le mail Matthias du 23/11 ; détail des questionnaires, accès VM et politique de snapshot.
- Toute phrase antérieure « nous avons testé » est à ignorer si non adossée à une entrée de preuve dans `tests/`.

## Clarification documentaire du périmètre d'installation (2026-11-23)
- [SOURCE] Pièce officielle SRC-01 relue directement : les **VM disponibles, le client SSH, Docker installé et Internet** figurent parmi les prérequis techniques, pas parmi les installations à faire réaliser en classe.
- [SOURCE] J1 impose cependant **« Créer un cluster »** ; aucun outil de bootstrap (kubeadm/k3d/K3s), ni installation manuelle complète, ni création individuelle sur les trois plateformes n'est prescrit.
- [SOURCE] Les « cas pratiques : installation » ciblent notamment le gestionnaire de journaux distribués (J2) et MongoDB et/ou PostgreSQL distribué (J3) ; les déploiements FluentD/Prometheus/OpenTelemetryOperator sont également à couvrir. **Namespace** n'est pas un item officiellement nommé.
- [PROPOSAL] Baseline préprovisionnée pour la fiabilité + création effective d'un cluster pédagogique jetable pendant J1 + TP applicatifs dans un environnement sûr. Préinstaller des dépendances ne dispense pas de réaliser les TP expressément prévus.
- [OPEN] Méthode exacte, outils et dimensionnement à tester après P1/rollback ; aucune VM ni composant n'a été modifié et aucun test passé.
- Détail et justification : [Installation vs prérequis](docs/requirements/INSTALLATION_SCOPE_REVIEW.md).

## Historique de proposition — maîtrise personnelle avant scénarisation (2026-11-23, remplacée ci-dessous)
- [SOURCE] Le syllabus J1 impose « Créer un cluster » et « Déployer une application sur plusieurs machines », sans outil imposé. Installation Docker/VM = prérequis, pas TP d'installation système.
- [PROPOSAL] **Deux prototypes distincts** à réaliser par le formateur uniquement **après** P1 et snapshot : (A) k3d multi-Node logique sur une VM jetable, puis (B) si capacité/isolation confirmées, K3s natif avec 1 server + 2 agents sur 3 VM lab pour démontrer de vraies machines invitées. Ni deux clusters simultanés ni 3 VM supplémentaires ne sont acquis.
- [PROPOSAL] Formateur : cycle complet sans contrainte de temps ; cours : manipulation guidée simplifiée, environnement de secours, chronométrage, 60 % pratique/40 % théorie sur **21 h**.
- [OPEN] Valider les deux modèles et le nombre réel de VM uniquement après tests, aucune commande de modification exécutée et aucun PASS déclaré.
- Analyse technique : [Stratégie de construction des clusters](docs/architecture/CLUSTER_BUILD_STRATEGY.md).

## Décision de travail : conception pédagogique et expérimentation synchronisées (2026-11-23)
- [DECISION] L'utilisateur refuse le séquencement « le formateur apprend d'abord, puis le cours est conçu ». **Dès le début**, chaque notion, démonstration et commande alimente simultanément le cours français, l'expérimentation sur son laboratoire, la mesure de temps/ressources, le corrigé et les preuves.
- [DECISION] Commencer avec **une seule VM** ENV-01 actuellement munie de K3s ; cible de laboratoire **k3d à plusieurs Node logiques**, si le préflight permet de le faire en sécurité. Ne pas introduire de seconde VM ni de prototype natif multi-VM à ce stade ; ces pistes antérieures ne sont pas l'ordre de travail actuel.
- [SOURCE] Ordre officiel jour 1 : monolithe/microservices, 12 facteurs, Docker/containers/images, puis cluster Kubernetes, architecture, déploiement/exposition/scaling. Démarrage de classe préparé dans [Ouverture/TP0](teaching/day-01/00_OUVERTURE_TP0.md) avec horaires *provisoires* et un bref script en français.
- [OPEN] K3s existant n'est **pas** autorisé à être désinstallé sans inventorier ses données/services et confirmer un point de retour. Le script de désinstallation K3s peut effacer les volumes persistants locaux et la datastore ; vérifier Docker/k3d, RAM/CPU, connectivité et K3s avant toute écriture.
- [OBSERVED? NON] Aucun nouveau résultat machine, aucun TP exécuté, aucun chronométrage réel ; programme pédagogique **PREPARED** seulement.

## Mise à jour observable et démarrage du RUNBOOK (2026-11-23 13:34 CET)
- [DECISION] Toute la formation est désormais scénarisée **en parallèle** des tests. On part du « Bonjour » de la classe, annonce les objectifs par demi-journée, effectue TP et correction, relève temps/ressources, puis **édite de nouveau** le programme. Ce n'est pas un workflow linéaire.
- [PROPOSAL] Fichier directeur [Runbook pédagogique](teaching/COURSE_RUNBOOK.md), calendrier JSON [TIMETABLE](teaching/TIMETABLE.json), contrôle `tools/check_timetable.py`, fiche [J1 ouverture](teaching/day-01/00_OUVERTURE_TP0.md). Version initiale : 6 demi-journées, 33 blocs, **44/44 ID officiels planifiés**, 756 minutes de pratique et 504 de théorie **prévisionnelles**, **aucune durée mesurée en répétition**.
- [OBSERVED] Préflight lecture seule ENV-01 reçu : Debian 12 QEMU/KVM, 2 vCPU, 7.8 GiB RAM, 5.3 GiB available, / 97 GB dont 87 libres ; Docker et k3d absents ; K3s actif avec 1 node Ready v1.36.3+k3s1. Voir [test log expurgé](tests/PREFLIGHT_ENV01_2026-11-23.md) et [inventaire](docs/architecture/INVENTORY_BASELINE.md).
- [USER STATED] VM volontairement jetable et backup déjà réalisé ; aucun contenu important à préserver. Retour arrière à partir de backup possible selon l'utilisateur ; restauration non observée.
- [OPEN] Aucune désinstallation ni installation réellement lancée ; prochain nettoyage K3s sur ENV-01 par utilisateur, puis Docker/k3d, test multi-nœud. Aucune étiquette `EXECUTED_PASS` attribuée aux TP.
- [OPEN] Pauses, rythme, QCM et répartition finale de temps restent à calibrer via répétition et niveaux des participants. Plan initial non figé.

## Déroulement réel de la préparation Docker/k3d (2026-11-23, après 13:34 CET)
- [OBSERVED] L'utilisateur a exécuté le script de désinstallation K3s sur **ENV-01**. Dans les dernières lignes transmises, `/usr/local/bin/k3s` et `/usr/local/bin/k3s-uninstall.sh` sont supprimés et le shell rend le prompt. **Exécution observée, succès complet pas encore confirmé par inspection post-opération.**
- [OPEN] Contrôler l'absence du binaire et du script ainsi que l'état du service K3s en lecture seule. Voir [journal d'inventaire/transition](tests/PREFLIGHT_ENV01_2026-11-23.md).
- [SOURCE/DECISION] Cette désinstallation est une préparation technique hors de la séance. Aucun thème J1 officiellement testé, aucune minute `actual_*` fictive dans le calendrier.

## K3s retiré — confirmation utilisateur (2026-11-23)
- [OBSERVED] Les 3 commandes post-uninstall sur ENV-01 ont renvoyé : `K3s executable absent`, `Uninstall script absent`, `inactive`. La désinstallation est **confirmée à ce niveau** ; ne prétend pas à un contrôle exhaustif des autres fichiers.
- [OBSERVED] Aucun test officiel Kubernetes J1/J2/J3 n'est passé. Aucun Docker/k3d installé à ce stade.
- [PROPOSAL] Étape suivante documentée dans [installation Docker Debian 12](infrastructure/DOCKER_ENGINE_DEBIAN12.md), selon instructions officielles Docker : inventaire paquets potentiellement conflictuels, mise à jour APT, installation `ca-certificates` et `curl`. Le moteur Docker n'est pas encore installé.
- [DECISION] Maintenir le [runbook pédagogique vivant](teaching/COURSE_RUNBOOK.md) et le [calendrier](teaching/TIMETABLE.json) en parallèle des manipulations de l'infrastructure de préparation, sans les compter dans les 21 h de cours.

## Correction d'interprétation PREP/CLASS et APT (2026-11-23)
- [DECISION] L'utilisateur a explicitement signalé que les longues commandes Debian/DPKG ne sont pas un début de classe. **PREP** = commandes sur la VM de préparation avant le cours et hors des 21 h ; **CLASS** = accueil 09:00, objectifs, 1er micro-TP monolithe/microservices, puis conteneurs et cluster. Chaque prochaine commande doit porter l'étiquette PREP ou CLASS.
- [PROPOSAL] [Fiche de première vraie séquence de classe](teaching/day-01/01_MONOLITHE_MICROSERVICES.md), bloc J1-AM-02, 09:15–09:40, mini-TP d'architecture 09:20–09:30. Scénario [COURSE_RUNBOOK](teaching/COURSE_RUNBOOK.md) enrichi ; toutes durées provisoires.
- [OBSERVED] Sortie finale d'APT fournie : hooks `ca-certificates`, avertissement `rehash` sur bundle `ca-certificates.crt`, `done` et prompt. Aucune erreur fatale dans **l'extrait**. Ni la sortie complète APT ni l'état de tous les paquets conflictuels n'est établi ; ne pas marquer Docker installé. Détails dans [DOCKER_ENGINE_DEBIAN12](infrastructure/DOCKER_ENGINE_DEBIAN12.md).

## PREP Docker et k3d — suite après contrôle des paquets (2026-11-23)
- [OBSERVED] `dpkg -l` envoyé : `ca-certificates` et `curl` présents avec `libcurl*` et `python3-pycurl` ; **aucun package Docker/containerd/runc conflictuel relevé dans cet extrait**. Cette commande n'installe pas Docker.
- [DECISION] **Ne pas rouvrir le débat PREP/CLASS**. L'utilisateur veut terminer la préparation des VM, puis seulement passer à la narration/TP réels, tout en gardant le [RUNBOOK](teaching/COURSE_RUNBOOK.md) vivant. L'installation Docker et k3d est strictement [PREP]; création du cluster dans `J1-09` est [CLASS/TP] (la préparer/tester mais ne pas remplacer sa réalisation).
- [PROPOSAL] Script reproductible dans [`prepare_debian12_docker_k3d.sh`](infrastructure/scripts/prepare_debian12_docker_k3d.sh), **2 phases** `docker` (APT officiel + hello-world) et `cli` (k3d version fixée v5.9.0 + kubectl 1.36 SHA256 + groupe docker). Aucun cluster créé dans PREP. Protocole : [Docker Debian 12](infrastructure/DOCKER_ENGINE_DEBIAN12.md).
- [OPEN] **Script créé/documenté mais non exécuté sur la VM**. La réussite Docker et les versions installées attendent les sorties de l'utilisateur ; aucun TP officiel J1 à J3 ne peut passer à EXECUTED_PASS.

## PREP confirmé sur ENV-01 → lancement du scénario CLASS (23/11/2026)
- [OBSERVED] Sorties fournies par l'utilisateur : `docker ps` fonctionne sans sudo (aucun conteneur dans la liste), Docker client ET serveur `29.10.0`, containerd `2.4.2`, runc `1.5.3` ; k3d `v5.9.0`, default K3s embarqué `v1.35.5-k3s1` ; kubectl `v1.36.6`, checksum `/tmp/kubectl: OK`. RAM `7.8 GiB` / available `7.3 GiB` (441 MiB used).
- [OBSERVED] Le script de PREP GitHub n'a pas été exécuté tel quel ; ce sont les commandes manuelles précédemment proposées. Les sorties soutiennent l'accessibilité du daemon et des CLIs. Le test `hello-world` n'a pas été présenté, **aucun cluster créé, aucune preuve de Pods/Nodes k3d**. Journal : [PREP Docker/k3d](tests/PREP_DOCKER_K3D_TOOLING_ENV01_2026-11-23.md).
- [SOURCE] `kubectl 1.36` vs `kube-apiserver 1.35` serait dans la plage officiellement permise de ±1 version mineure selon https://kubernetes.io/releases/version-skew-policy/ ; à confirmer avec un cluster réellement créé.
- [DECISION] **Préparation d'outillage terminée pour démarrer le déroulé de classe**. Basculer maintenant en **CLASS 09:00**, faire accueil/objectifs/tour de table, puis TP d'architecture monolithe/microservices ; ne plus prolonger la PREP avec des audits superflus. Les futurs tests de conteneur et de cluster sont à intégrer au bon endroit pédagogique.
- [PROPOSAL] `teaching/TIMETABLE.json` v0.2 : bloc J1-AM-02 `09:15–09:40` désormais 15 min théoriques / 10 min pratiques ; compensation sur J1-AM-03, total prévisionnel 504 min théorie + 756 min pratique = 40/60 %. Aucun temps réel mesuré.

## Première rubrique officielle re-conçue : démonstration suivie, pas TP autonome (2026-11-23)
- [DECISION] Retour explicite du formateur : **ne pas donner immédiatement une tâche autonome**. D'abord 4 min de présentation, ensuite **faire ensemble sur un vrai mini-service** monolithe puis microservices, constater une panne partielle, tirer les définitions des observations et vérifier la compréhension. Cycle **voir → faire ensemble → observer → expliquer → vérifier**.
- [SOURCE] Annexe originale SRC-01 (PDF 08/09/2026) relue directement, page 2 : J1 « Application monolithique versus Micro-services », puis « 12 facteurs » et « Faire évoluer une application vers les micro-services ». L'usage d'un démonstrateur Python n'est pas prescrit par la source ; c'est notre méthode pédagogique.
- [PROPOSAL] Séquence [J1-AM-02 réécrite en entier](teaching/day-01/01_MONOLITHE_MICROSERVICES.md) 09:15–09:40 : 09:15–09:19 introduction ; 09:19–09:30 simulation suivie ; 09:30–09:37 observations et débrief ; 09:37–09:40 synthèse.
- [PROPOSAL] [Script de démonstration](teaching/day-01/demo-architecture/demo.py) + [fiche de distribution](teaching/day-01/demo-architecture/README.md) : un processus monolithe (18080), puis Catalogue (18081) et Réservations (18082) séparés, arrêt Catalogue → `/health` de Réservations 200 mais `/reservations` 503. **Python3 à vérifier comme prérequis supplémentaire avant la classe**, le cours ne doit pas exiger de développement Python.
- [OBSERVED LOCAL TEST] Un cycle complet start/observe/stop/cleanup a fonctionné dans un environnement isolé d'essai de l'assistant, distinct de ENV-01 ; [journal local](tests/DEMO_ARCHITECTURE_LOCAL_2026-11-23.md). **Aucun essai ENV-01 ni chronométrage 4 stagiaires** ; pas de PASS pédagogique déclaré.
- [PROPOSAL] `teaching/TIMETABLE.json` v0.3 : 14 min théorie et 11 min manipulation guidée pour J1-AM-02, sans maintenir artificiellement 126/84 par demi-journée ; total prévisionnel 503 théorie / 757 pratique pour 21 h, à recalibrer. Conserver les 44 IDs.

## Retour pédagogique : premier scénario Python trop complexe, retiré du cours (2026-11-23)
- [DECISION] Le formateur a rejeté l'introduction par un gros script Python : trop de code et de concepts inconnus pour une première minute, donc impossible à expliquer simplement aux stagiaires.
- [DECISION] **Ne pas poursuivre, installer, distribuer ou utiliser** `teaching/day-01/demo-architecture/demo.py` dans le parcours actuel. Il reste historisé en Git seulement (prototype non retenu), pas de preuve de TP ou de reprise ENV-01.
- [PROPOSAL] Première rubrique officielle J1-01 : **09:15–09:25**, exemple familier d'un site de réservation, deux dessins réalisés en direct par le formateur, une question courte, aucune commande ni travail individuel. [Fiche simplifiée](teaching/day-01/01_MONOLITHE_MICROSERVICES.md).
- [PROPOSAL] J1-02/03 12-factor et évolution cloud-native **09:25–10:00**, premier Docker pratique **vers 10:00**. `teaching/TIMETABLE.json` v0.4 : 15 min récupérées pour la consolidation Docker, 44/44 IDs toujours planifiés, séances non mesurées, pas de quota fixe par demi-journée.
- [DECISION] **Une seule idée nouvelle à la fois**, commencer avec un objet connu et un croquis commenté ; réserver le terminal aux exercices où il éclaire réellement le point enseigné. Les consignes de classe doivent rester expliquables par le formateur sans compétence cachée en programmation.

## Ancienne micro-action (historique, remplacée par NEXT ci-dessus)
**[CLASS J1-AM-02 — 09:15–09:25]** Refaire oralement le tout début en **moins de 10 min**, avec une application de réservation connue : (1) deux fonctions dans une boîte monolithe ; (2) ces fonctions réparties dans deux services ; (3) une question sur la modification de la réservation. **Aucun Python, terminal ou exercice autonome.** Si cette version est comprise, poursuivre J1-AM-03 à 09:25 (12-factor) en micro-unités, puis les TP Docker vers 10:00. Ne pas ajouter de complexité inutile.

## Risques prioritaires
1. Volume officiel sur trois jours, y compris GitOps, bases de données distribuées, Fluentd, Prometheus, Grafana, OpenTelemetry Operator.
2. Topologie insuffisante pour illustrer réelle tolérance à la panne de nœud / réplication de base.
3. Consommation ressources du moniteur et outils d'observabilité.
4. Contexte d'accès à distance de quatre apprenants non testé.
5. Dépendance éventuelle à DNS, domaine public, TLS, HAProxy/Harbor/Jenkins personnels : **à éviter par défaut**.
6. Charge de configuration de Proxmox, virtualisation imbriquée et isolation réseau si proposée.

## À la fin de CHAQUE session de travail
- Mettre à jour ce fichier : **faits nouveaux, actions réalisées, tests pass/fail, fichiers modifiés, décision ouverte, prochaine commande unique**.
- Mettre `ROADMAP.md` à jour si un gate change.
- Reporter chaque protocole / résultat concret dans `tests/`.
- Ne pas garder la seule copie d'un fait dans un message ChatGPT.

## Pointeurs indispensables
- [خلاصهٔ عملیاتی فارسی](docs/mission/CONTEXT_FA.md)
- [Source register](docs/mission/SOURCE_REGISTER.md)
- [Official syllabus coverage](docs/requirements/SYLLABUS_COVERAGE.md)
- [Environment inventory](docs/architecture/INVENTORY_BASELINE.md)
- [Lab alternatives](docs/architecture/LAB_OPTIONS.md)
- [Test plan](tests/TEST_STRATEGY.md)
- [Project instructions](handoff/PROJECT_PROMPT.md)
