# Installation et préprovisionnement — lecture du programme officiel

Date de revue : 2026-11-23. Statut : [SOURCE] pour les citations et constats de lecture, [PROPOSAL] pour l'ingénierie pédagogique. **Aucun test ni accord de méthode d'Ambient IT n'est revendiqué.**

## Sources consultées directement
- [SOURCE] SRC-01 : `Annexe-1-Fiche-descriptive-formation-kubernetes.pdf`, version 08/09/2026, 5 pages, pièce jointe au courriel Matthias du 30/10/2026. Pages 2 à 4 pour le programme ; page 1 pour les objectifs.
- [SOURCE] SRC-02 : `Guide à destination de nos formateurs.docx.pdf`, version 20/05/2025, pages 1 à 5.
- [SOURCE] SRC-07 : mail Matthias du 23/11/2026, formation interentreprises devant respecter le programme et ses TP.
- Les pièces brutes restent hors dépôt ; voir `docs/mission/SOURCE_REGISTER.md`.

## Distinction fondamentale
1. [SOURCE, p.2] Les **pré-requis techniques** sont « Un client SSH et des machines virtuelles à votre disposition », « Docker installé », « Accès à internet sans restriction ». Ce sont des prérequis d'entrée et non une consigne de faire installer Docker ou de créer les VM par chaque stagiaire pendant la formation.
2. [SOURCE, p.2] Le programme J1 exige explicitement « Créer un cluster : sur votre poste de travail, dans votre datacenter ou dans le cloud ». Le programme **ne prescrit ni kubeadm, ni k3d, ni K3s, ni création sur les trois plateformes, ni installation manuelle de chaque composant, ni création par chaque stagiaire**.
3. [SOURCE, p.2] « Installer et exécuter des images Docker » concerne le travail avec les **images/conteneurs** ; il ne dit pas « installer Docker Engine ». « Créer ses propres images » requiert de montrer la construction d'une image.
4. [SOURCE, p.2-3] « Faire évoluer une application vers les micro-services » et « Déployer ses micro-services » ne prescrivent pas l'écriture d'une application entière depuis zéro. Une application fil rouge pré-écrite et modifiée/déployée peut servir, si l'évolution et les manipulations sont observables.
5. [SOURCE, p.3] Des **cas pratiques** explicites imposent de traiter des déploiements kubectl+YAML, des réplicas, de l'**installation d'un gestionnaire de journaux distribués**, du rolling update et du déploiement continu GitOps avec ArgoCD. Préparer les manifests et dépendances avant la session n'est pas la même chose que supprimer l'activité de déploiement/installation prévue.
6. [SOURCE, p.3-4] Jour 3 : « Cas pratique : installation de MongoDB et/ou PostgreSQL en mode distribué ». La rubrique observabilité indique « Déploiement d'une solution » FluentD, Prometheus, OpenTelemetryOperator, et présente Grafana comme outil de visualisation. Il ne s'agit pas d'un ordre de faire installer chacun de ces produits depuis zéro par chacun des quatre participants, mais leurs rubriques et opérations de déploiement doivent être couvertes loyalement.
7. [SOURCE, p.2-4] Le terme **Namespace** n'apparaît pas comme rubrique officielle distincte. Il peut être employé comme outil de structuration/isolement pédagogique, sans substituer une rubrique officielle.
8. [SOURCE, guide p.1, p.3-4] Communiquer les prérequis logiciels/version/accès/RAM/droits 7 jours avant ; tester tôt ; alterner séquences théorie et TP, projet fil rouge, premier TP tôt. Le guide recommande même de prévoir des VM/installeurs de secours.
9. [SOURCE, mail 23/11] Respect de l'ensemble du programme interentreprises demandé. Méthodes TP/démo vs individuel pour chaque sujet **non fixées explicitement**.

## Matrice de portée (lecture et proposition)
| Élément | Exigence textuelle | Préparer avant cours ? | Action observable à couvrir en cours |
|---|---|---|---|
| VM / Linux / SSH / Docker Engine / accès Internet | Prérequis techniques | **Oui, par défaut** | Vérifier les prérequis ; pas d'installation OS/Engine de zéro demandée |
| Images Docker / Dockerfile | J1 conteneurs | Docker préinstallé | Pull/run/inspect/exec ; construire et exécuter une image |
| Création de cluster Kubernetes | J1 « Créer un cluster » | Une base stable peut déjà exister | **Créer un cluster de laboratoire jetable**, au minimum en TP guidé ou démo reproductible, avec validation des nœuds. Ne pas se limiter à en utiliser un sans enseigner sa création |
| Control Plane, kubectl, applications et plusieurs machines | J1 | Démo de secours possible | Explorer architecture, déployer et exposer, observer programmation sur plusieurs nœuds et scaling |
| Namespace | Non cité expressément | Possible | Option pédagogique utile, pas obligation autonome du programme |
| ConfigMap/Secret/Services/Jobs/ReplicaSet/DaemonSet/YAML | J2 | Manifests modèles préécrits possibles | Manipuler réellement les objets et observer les sorties |
| Gestionnaire de journaux distribués | J2 « Cas pratique : installation » | Charts/manifests/téléchargements préparés | Déployer ou installer le composant dans le lab et prouver la collecte ; éviter seule présentation statique |
| ArgoCD | J2 « Cas pratique : Déploiement continu GitOps » | Peut être préinstallé si nécessaire | Un changement Git doit réellement atteindre la charge Kubernetes via Argo CD |
| MongoDB ou PostgreSQL distribué | J3 « Cas pratique : installation » | Images/scripts prêts | Installation/déploiement observable ; prouver réplication si revendiquée, ne pas assimiler StatefulSet à réplication |
| FluentD, Prometheus, OpenTelemetryOperator, Grafana | J3 | Dépendances et images préchargées et/ou env enseignant prêts | Montrer le déploiement des trois solutions citées et les signaux réels ; Grafana comme visualisation ; distinguer TP et démo, mesurer charge |
| Production / cloud managé / installation kubeadm complète | Principes abordés, sans outil imposé | Oui (support conceptuel) | Expliquer comment cela se déploie, limites du lab ; ne pas promettre un vrai cluster HA productif |

## Proposition pédagogique pour test, pas décision finale
- [PROPOSAL] **Architecture à deux états** : VM Linux avec Docker/SSH/outils et un cluster de référence préparé (fallback) ; **cluster éphémère distinct créé pendant la séquence J1**, si les mesures de ressources et l'isolation le permettent.
- [PROPOSAL] L'environnement prêt sert à garantir J2/J3 en cas d'échec/retard du TP de création ; sa préparation préalable ne dispense pas d'enseigner la création.
- [PROPOSAL] Utiliser l'application fil rouge et manifests pré-écrits ; manipuler les images, déploiements et mises à jour au lieu de consacrer les 21 h à installer l'infrastructure de base.
- [OPEN] Valider par PERF-01/03 et snapshot/restore si deux clusters simultanés sont réalisables, ou si un modèle séquentiel/rebuild est nécessaire.
- [OPEN] Ni l'outil de création, ni le caractère individuel de chaque installation ne sont spécifiés dans la pièce officielle. Si choix pédagogique ambigu au détriment d'un TP explicite, demander validation à Matthias.
- [OPEN] Aucun changement de ressources ou installation ne découle de cette revue documentaire.

## Effet sur la prochaine étape
**P1 audit de lecture seule et capacité de rollback demeure la prochaine action.** Avant d'installer un second cluster, il faut identifier VM/hyperviseur, capacité/snapshots, versions et isolation. Réviser ensuite LAB-01 pour tester une création sur environnement jetable ; ne pas changer de phase sur une simple lecture documentaire.
