# Matrice de couverture du programme officiel Kubernetes

**Référence unique** : document Ambient IT « Formation Kubernetes » en 5 pages, version **08/09/2026**, joint au mail Matthias **30/10/2026**. Référence : `SRC-01` dans `docs/mission/SOURCE_REGISTER.md`.

## Légende
- `OFF` = explicitement dans le syllabus officiel (réécrit ici synthétiquement).
- `TP` = TP participant, `DEMO` = démonstration, `CONCEPT` = théorie/échanges ; toutes ces méthodes sont **des hypothèses à valider**.
- `NOT_TESTED` jusqu'au passage effectif de protocole. Les numéros LAB font référence aux plans de chaque jour.
- Un thème peut apparaître deux fois (ex. architectures et composants) ; conserver les deux contextes.

## Jour 1 — Microservices, conteneurs, fondamentaux Kubernetes
| ID | Exigence OFF du syllabus | Méthode cible [PROPOSAL] | Lab | État |
|---|---|---|---|---|
| J1-01 | Monolithe vs microservices | CONCEPT + schéma comparé | LAB-01 | NOT_TESTED |
| J1-02 | « 12 facteurs » et bonnes pratiques cloud | CONCEPT + observation config | LAB-01 | NOT_TESTED |
| J1-03 | Faire évoluer une application en microservices | CONCEPT + application fil rouge | LAB-01 | NOT_TESTED |
| J1-04 | Docker et containerd, vue d'ensemble | CONCEPT + inspection | LAB-01 | NOT_TESTED |
| J1-05 | Installer/faire tourner des images Docker | TP | LAB-01 | NOT_TESTED |
| J1-06 | Interagir avec conteneurs | TP | LAB-01 | NOT_TESTED |
| J1-07 | Construire ses images | TP Dockerfile | LAB-01 | NOT_TESTED |
| J1-08 | Registres publics vs privés | CONCEPT + démo optionnelle | LAB-01 | NOT_TESTED |
| J1-09 | Créer cluster poste local / datacenter / cloud | TP local + variantes conceptuelles | LAB-01 | NOT_TESTED |
| J1-10 | Architecture control plane et node | CONCEPT + inspecter composants | LAB-01 | NOT_TESTED |
| J1-11 | Cycle de vie requête kubectl | CONCEPT + TP | LAB-01 | NOT_TESTED |
| J1-12 | Déployer application sur plusieurs machines | TP multi-node validé | LAB-01 | NOT_TESTED |
| J1-13 | Explorer l'application | TP get/describe/logs/exec | LAB-01 | NOT_TESTED |
| J1-14 | Exposer application au réseau | TP Service/port-forward | LAB-01 | NOT_TESTED |
| J1-15 | Passage à l'échelle | TP replicas | LAB-01 | NOT_TESTED |

## Jour 2 — Objets clés et déploiement de microservices
| ID | Exigence OFF du syllabus | Méthode cible [PROPOSAL] | Lab | État |
|---|---|---|---|---|
| J2-01 | Présentation Pods | CONCEPT + TP | LAB-02 | NOT_TESTED |
| J2-02 | Interagir Pods | TP | LAB-02 | NOT_TESTED |
| J2-03 | ConfigMaps et Secrets | TP (faux secrets) | LAB-02 | NOT_TESTED |
| J2-04 | Services ClusterIP, NodePort, LoadBalancer, Headless | TP + cas limites | LAB-02 | NOT_TESTED |
| J2-05 | Création services et exposition app | TP | LAB-02 | NOT_TESTED |
| J2-06 | Labels pour organiser pods | TP selectors | LAB-02 | NOT_TESTED |
| J2-07 | Stratégies de déploiement cloud-native | CONCEPT | LAB-02 | NOT_TESTED |
| J2-08 | Jobs et calcul intensif | TP job fini | LAB-02 | NOT_TESTED |
| J2-09 | Déploiement via kubectl + YAML | TP | LAB-02 | NOT_TESTED |
| J2-10 | ReplicaSets et DaemonSets | TP / démonstration multi-node | LAB-02 | NOT_TESTED |
| J2-11 | Exercice des réplicas | TP | LAB-02 | NOT_TESTED |
| J2-12 | Installation gestionnaire de journaux distribués | TP assisté / DEMO, composant à choisir | LAB-02 | NOT_TESTED |
| J2-13 | Deployments et stratégie de mise à jour | TP | LAB-02 | NOT_TESTED |
| J2-14 | Exercice Rolling update | TP vérifié | LAB-02 | NOT_TESTED |
| J2-15 | Gérer mises à jour applicatives | TP rollback | LAB-02 | NOT_TESTED |
| J2-16 | Techniques blue/green et canary | DEMO + analyse trafic | LAB-02 | NOT_TESTED |
| J2-17 | TP GitOps / déploiement continu Argo CD | TP réellement relié à Git | LAB-02 | NOT_TESTED |

## Jour 3 — Persistance et observabilité Kubernetes
| ID | Exigence OFF du syllabus | Méthode cible [PROPOSAL] | Lab | État |
|---|---|---|---|---|
| J3-01 | Volumes volatils / persistants, PV / PVC | TP création/écriture/redéploiement | LAB-03 | NOT_TESTED |
| J3-02 | Bases de données distribuées, StatefulSet | CONCEPT + démo multi-node fidèle | LAB-03 | NOT_TESTED |
| J3-03 | TP MongoDB et/ou PostgreSQL « en mode distribué » | TP/démo, prouver réplication si revendiquée | LAB-03 | NOT_TESTED |
| J3-04 | Introduction observabilité OpenTelemetry | CONCEPT | LAB-03 | NOT_TESTED |
| J3-05 | Monitoring, logs, metrics, traces API | CONCEPT + exemples | LAB-03 | NOT_TESTED |
| J3-06 | Stratégie cloud-native d'observabilité | CONCEPT + diagramme | LAB-03 | NOT_TESTED |
| J3-07 | Déployer collecteur de logs Fluentd | TP assisté ou DEMO validée | LAB-03 | NOT_TESTED |
| J3-08 | Déployer collecte metrics Prometheus | TP assisté ou DEMO validée | LAB-03 | NOT_TESTED |
| J3-09 | Déployer corrélation traces OpenTelemetry Operator | DEMO/TP préparée et reproductible | LAB-03 | NOT_TESTED |
| J3-10 | Visualisation unifiée Grafana | TP lecture dashboard / métrique | LAB-03 | NOT_TESTED |
| J3-11 | Composants API server, contrôleurs, proxy réseau, infrastructure | observation/CONCEPT | LAB-03 | NOT_TESTED |
| J3-12 | Identifier problèmes au sein d'un cluster | TP scénarios de diagnostic | LAB-03 | NOT_TESTED |

## Objectifs officiels transverses
- Intérêt de Kubernetes/microservices ; application cloud native à échelle.
- Déploiement Kubernetes en production (**principes, non promesse de construire un vrai cluster prod**).
- Auto-scaling des applications ; disponibilité/auto-réparation.
- Stockage volumes ; monitoring avancé ; mises à jour automatisées.
- 60 % TP / 40 % théorie, prérequis Linux/containers et accès SSH/VM/Docker/Internet.

## Non imposé explicitement par cette annexe
- **Jenkins**, **Harbor**, **HAProxy**, **Proxmox**, installation de DNS/TLS public, `imagePullSecrets`, `Helm` ou cert-manager ; tous peuvent être introduits uniquement comme **outils auxiliaires** si justifiés par un thème officiel.
- **Harbor n'est pas synonyme de registre privé obligatoire**. Des images publiques suffisent pour l'essentiel ; si un registre privé est retenu, prévoir TLS validé et faux identifiants.
- Le syllabus ne précise **pas** installation de chaque outil par chaque étudiant ni l'obligation d'une architecture HA de production.

## Critère de couverture
Un ID est couvert seulement si :
1. diapositives/consignes associées identifiables ;
2. méthode annoncée et durée justifiée ;
3. sortie ou démonstration testée et reproductible ;
4. critère d'évaluation observable ;
5. absence de contradiction avec le syllabus officiel.
