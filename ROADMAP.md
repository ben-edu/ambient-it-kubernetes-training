# ROADMAP — préparation de la session Kubernetes (7–9 décembre 2026)

## Priorité approuvée 24/11/2026
Conserver P0–P10 et jalons administratifs. Dans P2–P9 : stratégie (approuvée/documentée) → spécification CloudShop ([v0.1 approuvée](docs/architecture/CLOUDSHOP_J1_AM_SPEC.md)) → [prototype PREPARED](labs/cloudshop/README.md)/mesures → storyboard → six ressources → contrôle visuel/technique → répétition. Itérer par demi-journée ; anticiper J3 pour P6 et 30/11. Voir [stratégie](docs/pedagogy/STRATEGY.md), [design](docs/pedagogy/VISUAL_DESIGN_SYSTEM.md). Aucun PASS nouveau ni dimensionnement final.

Dernière mise à jour : 2026-11-23. **Aucune phase de test n'est encore validée.** Dates indicatives ; ne pas confondre un objectif avec un engagement Ambient IT.

## Principes de planification
- Base contractuelle : 3 jours, 21 h, 40 % théorie et 60 % TP.
- Le programme interentreprises est obligatoire en totalité ; distinguer **TP réalisé**, **démonstration reproductible**, **exposé/analyse** et documenter la couverture.
- Préparer 4 postes participants + 1 poste formateur, mais ne pas figer leur dimensionnement sans test.
- Les cycles de cours mélangent immédiatement **expliquer → manipuler → observer → corriger**.
- Les ressources techniques sont validées **en conditions réalistes et sans exposition d'infrastructure de production**.

## Gates et phases
| Phase | Travail | Critère de passage | Statut |
|---|---|---|---|
| P0 — Sources | Recenser programme 08/09, guide formateur, commande/contrat, emails 30/10–23/11 ; vérifier les versions. | Aucune obligation ne repose seulement sur une supposition. | DONE (recensement, pas archivage des originaux) |
| P1 — Reconnaissance | Inventorier VM ENV-01 et VM Argo CD distincte, mesurer ressources et réseaux, établir sauvegarde/snapshot. | Inventaire daté, aucune donnée sensible publiée, rollback connu. | IN PROGRESS (ENV-01 outillage préparé ; ENV-02 non auditée, restore non testé) |
| P2 — Matrice pédagogique | Faire correspondre chaque sujet officiel à objectif, activité, vérification et durée. | Couverture à 100 % de l'annexe ; distinction démonstration/TP. | IN PROGRESS (ouverture J1 préparée en parallèle de P1, non testée) |
| P3 — Prototype jour 1 | Valider Docker, création cluster, composants, kubectl, déploiement, exposition, scale, multi-nœud. | Tous les scripts passent sur environnement vierge, durée mesurée. | IN PROGRESS (prototype CloudShop PREPARED, CS-01a API locale validée, aucun CS complet) |
| P4 — Prototype jour 2 | ConfigMap, Secret, Services, Labels, Job, ReplicaSet/DaemonSet, logs, update, blue/green/canary, Argo CD. | Flux Git → Argo CD → Kubernetes validé sans credentials réels. | NOT STARTED |
| P5 — Prototype jour 3 | PV/PVC, StatefulSet, base de données et limites de distribution, Fluentd, Prometheus, Grafana, OTel, diagnostic. | Installation/replay documentés, charge mesurée, solution de secours. | NOT STARTED |
| P6 — Capacité et accès | Rejouer labs avec 4 clients simulés, mesurer CPU/RAM/disk, tester accès à distance, port-forward et reset. | Dimensionnement défendable des 4+1 VM et exigences réseau précisées. | NOT STARTED |
| P7 — Coordination Ambient IT | Transmettre nombre VM, vCPU/RAM/stockage et demandes d'accès ; traiter contrat et questionnaires de positionnement. | Accord écrit de mise à disposition et modalités techniques fixées. | BLOCKED BY P6 + company |
| P8 — Supports | Créer slides sur modèle fourni, fiches TP/solutions, versions « bonus », QCM final, support prerequis. | 3 jours relus, exécutable, cohérents avec annexe, contenu numérique prêt. | NOT STARTED |
| P9 — Répétition générale | Tester tout depuis snapshot sous les droits d'un apprenant et scénarios de panne. | Aucun TP essentiel non testé ; temps réaliste et fallback prêt. | NOT STARTED |
| P10 — Livraison | Classe les 07–09/12, émargements, QCM et satisfaction, bilan Digiforma, facture. | Traces conformes aux obligations du guide/contrat. | NOT STARTED |

## Jalons importants
- **23/11/2026** : Matthias confirme **4 participants**, questionnaires relancés, Ambient IT peut fournir des VM, « pas de restriction réseau attendue », couverture intégrale du programme interentreprises obligatoire.
- **30/11/2026** : cible pour communiquer les prérequis techniques (guide : 7 jours avant).
- **07/12/2026** : démarrage 09:00, prévoir installation et test de connexion au moins 15 minutes avant.
- **09/12/2026** : fin de formation 17:00, évaluation et bilan. Le règlement est prévu sous 60 jours après réception de facture et complétion des pièces selon le document de commande.

## Ordre immédiat de travail
1. Lire [HANDOFF.md](HANDOFF.md).
2. [OBSERVED 23/11] ENV-01 : K3s supprimé et contrôlé ; Docker 29.10, k3d 5.9.0, kubectl 1.36.6 disponibles ; voir [préparation validée par sorties](tests/PREP_DOCKER_K3D_TOOLING_ENV01_2026-11-23.md). Image/cluster pas encore testés.
3. [DECISION] [Spécification CloudShop J1-AM v0.1](docs/architecture/CLOUDSHOP_J1_AM_SPEC.md) approuvée ; [prototype](labs/cloudshop/README.md) PREPARED ; **NEXT : essais ciblés Kubernetes et dimensionnement avant 30/11, puis conception J1-PM** (J1-AM 210/210 min en brouillon, pas de gate final) (J1-AM-05 conçu en brouillon, 165/210 min) (J1-AM-04 scénario et LAB-01 rédigés, distribution et CS-02 preuves ouvertes) (accord global de poursuite malgré réserve esthétique ; J1-AM-03 S09–S15 conçu en brouillon, 60/210 min) (v0.1 rejetée, correction illustrée ; livraison HTML/PPTX/PDF et packs approuvée, non produite) (CS-08f PASS, stop 11.465 s/run 2.215 s, même image, config effective ; replay version/panne et pics restent ouverts, à regrouper en répétition ciblée ; tests Kubernetes et dimensionnement non validés) (CS-08e 14/14 HTTP, DNS interne et équivalence CS-03c confirmés, stats 66.96 MiB quatre conteneurs) (CS-08d trois nouveaux conteneurs 1.0 actifs et réseau neuf observés ; temps create/run non fournis) (CS-08c références des deux sauvegardes confirmées, réseau original préservé) (CS-08b stop 13.790 s, rm 1.016 s, quatre conteneurs supprimés, registry et trois sauvegardes conservés, Endpoints=0) (CS-08a trois OOM=false, endpoints réseau Catalogue/Commandes ; cause exit137 non démontrée) (CS-09a mesures instantanées observées, 82.52 MiB cinq conteneurs, pics/replay ouverts) (CS-07e trois publications réussies, quatre tags registry, digests consignés) (CS-07 critères techniques validés, push 3.785 s, pull avec cache 2.216 s, digest identique) (CS-07c TLS et HTTP 401/200 validés) (fichiers de sécurité préparés et certificat vérifié) (pull public registry:3 réussi 6.224 s) (CS-06 dégradation et reprise technique validées, temps start 0.673 s) (CS-05 technique et UI validés, temps non fournis) (CS-04 critères techniques validés, capture/mesures à relever) (CS-03c deux boutiques accessibles selon utilisateur, preuves d'équivalence et mesures à compléter) (CS-03b réseau/DNS/commande nominale validés) (images inspectées, temps de build non fournis) (CS-01f/CS-02 déclarés conformes par utilisateur, preuves et mesures à revalider ; promotion HTTP validée) (CS-01d régression HTTP 6/6 validée ; CS-01c build 11.208 s) (CS-01b UI nominale validée, RAM 15.66 MiB et CPU 0.01 % instantanés, correctif HTTP candidat validé) (CS-01a API nominale validée, docker run 1.177 s) (PREP-01g image reconstruite et sauvegarde confirmées ; avertissement/temps à revalider au replay) (premier build PREP-01e réussi en 21.071 s avec avertissement ; [journal](tests/CLOUDSHOP_ENV01.md)). PREP-00 validé après correction ; CS-04 critères techniques validés, autres preuves ouvertes ; dimensionnement inchangé.
4. Ne pas dimensionner ni demander les 5 VM avant des mesures réelles ; P1 reste partiellement ouvert pour ENV-02 et les méthodes de reset.

[PREPARED 24/11] [K3D_ENV01](tests/K3D_ENV01.md) : prochaine micro-action K3D-00, lecture seule. Tests Kubernetes et capacité non exécutés ; J1-AM brouillon complet, ressources VM non fixées.

[OBSERVED 24/11 18:30:59] K3D-00 PASS lecture seule, ressources et absence cluster confirmées ; [K3D-01](tests/K3D_ENV01.md) PREPARED, création et mesures à exécuter. Aucun dimensionnement final.

[OBSERVED 24/11] K3D-01a création/3 Ready PASS, 69.589s, RAM 1.2Gi used / 6.5Gi available ; pods système ContainerCreating, stabilisation ouverte. NEXT K3D-01b lecture seule. P3/P6 non clôturées.

[OBSERVED 24/11] K3D-01b PASS disponibilité système et metrics-server, 3 Ready, 4 deployments 1/1, ServiceLB 3/3, 2 jobs Complete. 1.6Gi used/6.1Gi available, 88G libre. K3D-02a import des images PREPARED ; P3/P6 non clôturées.

[OBSERVED 24/11] K3D-02a import k3d réussi selon sortie, 58.143s, vérification crictl échouée ; contrôle corrigé ctr PREPARED. Aucun déploiement ni mesure post-import observés.

[OBSERVED 24/11] K3D-02a-check ctr indisponible sur 3 nodes. Mesures post-import 1.6Gi used/6.1Gi available, disque 5.4G used/87G libre. NEXT contrôle API Node.status.images ; pas de réimport ni PASS indépendant.

[OBSERVED 24/11] K3D-02a import et présence via Node.status.images sur trois nodes PASS ; K3D-02b manifeste initial PREPARED, déploiement non exécuté. Aucun dimensionnement final.

[OBSERVED 24/11] K3D-02b PASS déploiement initial et placement sur deux nodes logiques ; K3D-02c Service catalogue et test métier PREPARED. P3/P6 non clôturées.

[OBSERVED 24/11] K3D-02c PASS DNS/Service/commande métier inter-nœuds, deux logs confirmés. K3D-03 accès contrôlé navigateur PREPARED. Aucun test de scaling ni dimensionnement final.

[OBSERVED 26/11] K3D-03 PASS navigateur et commande 50 EUR, échec initial historisé ; K3D-04a scale et répartition PREPARED. P3/P6 non clôturées, aucune taille VM fixée.

[OBSERVED 26/11] K3D-04a scale et placement 3 nodes PASS, 30 commandes réussies mais toutes sur gpr6b. Répartition à revalider, top incomplet, RAM 1.8Gi used/6.0Gi avail. NEXT K3D-04b contrôle ciblé, sans rescale.

[OBSERVED 26/11] K3D-04b PASS répartition 9/12/9, 30/30 commandes réussies, 4 pods 59Mi/4m au relevé. K3D-05 auto-réparation ciblée PREPARED ; P3/P6 non clôturées. Priorité capacité J2/J3 ensuite.

[OBSERVED 26/11] K3D-05 PASS remplacement d'un Pod Commandes, 3 Ready et commande après récupération. K3D J1-PM preuves techniques principales disponibles, pas gate de répétition. [ADV-00](tests/ADVANCED_CAPACITY_ENV01.md) PREPARED, préconditions charges avancées et capacité ; P4/P5/P6 restent ouverts. Préférence corrigée 25/11 pool Proxmox délégué si disponible, sinon 5 VM, quota initial non benchmarké.

[OBSERVED 26/11] ADV-00 lecture seule PASS, local-path et marge hôte confirmés, Helm non détecté, point de retour actuel non confirmé. ADV-01 test léger PVC/emptyDir et identité StatefulSet PREPARED ; aucun résultat ni dimensionnement final.

[OBSERVED 26/11] ADV-01 PASS PVC vs emptyDir et identité StatefulSet, 17.682s initial/12.029s suppression+attentes, 1.8Gi used/6.0Gi avail. ADV-02a point de retour à confirmer, PostgreSQL Primary/Standby proposé. P5/P6 non clôturées.

[USER STATED 26/11] Snapshot ENV-01 réussi, restauration non testée. ADV-02b acquisition/import image PostgreSQL officielle 17.12-bookworm PREPARED ; aucune DB déployée ni réplication observée.


[OBSERVED 26/11/2026] ADV-02b EXECUTED_FAIL (pull PASS, import FAIL) : postgres:17.12-bookworm, Docker ID et RepoDigest sha256:1eff563f6c868b9b433566e9f3cf6e5c79fbd3b95bf70ec7277d376cdbfc50d7, amd64, 645702340 octets, pull 22.352s. Import 102.737s : erreur sur les trois nodes, code 1 des processus internes, content digest sha256:ef7063654dfa61c01abbc76123da77b79483f8b481a7dbd5dc43d1bd47d386d5 not found ; k3d imprime malgré cela Successfully imported et le bloc continue. Aucun postgres dans Node.status.images à ce relevé. RAM 7.8Gi total/1.8Gi used/6.0Gi available, swap 974Mi total/0 utilisé (précédemment 0 total, cause non établie), disque 97G/6.5G used/86G available. Différence disque ~1.1G arrondie, non attribuable exclusivement à l'image ; pas de pic mesuré. Aucun DB déployé.
[PROPOSAL] ADV-02b-fix1 : vérifier DriverStatus Docker et le binaire ctr directement (les anciennes commandes k3s ctr échouaient), puis importer uniquement linux/amd64 sur server-0 via docker save --platform et ctr sans --all-platforms, avec pipefail et contrôle indépendant. Aucun redémarrage, changement réseau, nettoyage ni déploiement DB. Hypothèse index multi-plateforme incomplet avec containerd image store, cohérente avec https://github.com/k3d-io/k3d/issues/1538 et https://docs.docker.com/reference/cli/docker/image/save/ ; cause locale non démontrée. Les deux autres nodes attendent le résultat. P5/P6 restent ouverts.


[OBSERVED 26/11/2026] ADV-02b-fix1 EXECUTED_PASS sur server-0 : Docker Driver=overlayfs, DriverStatus driver-type io.containerd.snapshotter.v1 ; ctr direct client/serveur v2.2.3-k3s1. Import linux/amd64 via docker image save --platform et ctr en 25.408s, référence docker.io/library/postgres:17.12-bookworm, manifeste OCI sha256:c7a16500f728a9c09731e772f228ee7a29615585e8019772f05b620522f62d03, 155.0 MiB, label io.cri-containerd.image=managed. RAM 1.8Gi used/5.9Gi available, swap 974Mi/0 used, disque 6.7G used/86G available. Hypothèse multi-plateforme renforcée, cause exacte du digest absent non démontrée ; taille ctr et taille Docker non directement comparables. Pas de preuve d'exécution DB, agents non encore corrigés.
[PREPARED] ADV-02b-fix2 : appliquer séquentiellement la même méthode aux agents 0 et 1 sans nouveau pull ni réimport du server ; vérifier référence/digest OCI/plateforme dans les trois stores ctr, état nodes et ressources. Aucun nouveau workload, pas de suppression ni changement réseau. Node.status.images informatif (délai/liste limitée). P5/P6 ouverts.


[OBSERVED 26/11/2026] ADV-02b-fix2 EXECUTED_PASS : imports agent-0 18.879s, agent-1 27.855s, trois stores ctr référence docker.io/library/postgres:17.12-bookworm, manifeste sha256:c7a16500f728a9c09731e772f228ee7a29615585e8019772f05b620522f62d03, linux/amd64, 155MiB, label managed. Trois nodes Ready v1.35.5+k3s1, Catalogue s6njg et Commandes 2bpmq/4jff9/7cmsq Running 1/1, zéro restart. RAM 1.8Gi used/5.9Gi available, swap 974Mi/0 used, disque 7.9G used/85G avail. ADV-02b acquisition/distribution EXECUTED_PASS après correction ; échec initial conservé. Pas de pic ni exécution PostgreSQL observés.
[PREPARED] ADV-02c : Primary seul sur agent-0, namespace cloudshop-db, StatefulSet/Service headless/PVC 2Gi local-path, credentials lab générés localement, rôle replication et pg_hba SCRAM limité au PodCIDR agent-1 (assertion avant mutation). Image déjà importée avec Never. Ressources proposées 100m/128Mi requests, 500m/512Mi limits, shared_buffers 64MB ; non benchmarkées. Aucun accès public, pas de TLS DB (lab isolé), pas de modification CloudShop. Standby sur agent-1 ensuite, pas de réplication revendiquée avant preuve. Manifest versionné labs/day-03/kubernetes/postgres-primary.yaml ; sources PostgreSQL 17 warm-standby, runtime-config-replication et README image officielle. P5/P6 restent ouverts.


[OBSERVED 26/11/2026] ADV-02c EXECUTED_PASS : fetch origin/main d21b633, namespace cloudshop-db, Secret pg-lab-auth, ConfigMap, Service headless et StatefulSet créés ; apply+rollout 15.292s. pg-primary-0 Ready 1/1 sur agent-0, IP10.42.1.8, zéro restart ; PVC data-pg-primary-0 Bound 2Gi RWO local-path, PV pvc-9cc880e1-75b8-4181-8922-3ce7caffa934. PostgreSQL 17.12 Debian amd64, pg_is_in_recovery=f, rôle replicator login=t replication=t, pg_hba_file_rules replication/replicator/10.42.3.0/scram-sha-256 sans erreur, wal_level replica. top pods metrics not available yet ; hôte 1.9Gi used/5.9Gi available, swap 974Mi/0 used, disque 7.9G used/85G avail. Aucun secret transmis. Pas de Standby ni réplication observés.
[PREPARED] ADV-02d : Standby agent-1, StatefulSet/PVC indépendant 2Gi local-path, Service headless, initContainer pg_basebackup -X stream -R sur PVC staging puis renommage, passfile 0600 dans emptyDir RAM à partir du Secret existant, jamais affiché ; bootstrap préserve standby existant et refuse état partiel. Pas de TLS ni failover automatique/slot permanent, wal_keep_size 64MB (lab faible charge seulement), pas de HA hôte. Vérifier deux vues streaming puis écriture post-bootstrap et lecture Standby avec délai borné. Mesurer ressources. Manifest labs/day-03/kubernetes/postgres-standby.yaml, image Never, limites proposées identiques au Primary. P5/P6 restent ouverts.


[OBSERVED 26/11/2026] ADV-02d EXECUTED_PASS : apply+rollout 14.320s, pg_basebackup 30903 kB et Base backup complete. Primary 10.42.1.8 agent-0, Standby 10.42.3.11 agent-1, deux Pods Ready 1/1 zéro restart ; PVC distincts 2Gi RWO local-path, PV Primary pvc-9cc880e1-75b8-4181-8922-3ce7caffa934 et Standby pvc-4c43f81b-953b-44eb-bd56-53064d337175. Assertions recovery f/t franchies selon poursuite du bloc ; pg_stat_replication cloudshop-standby streaming/async client 10.42.3.11, pg_stat_wal_receiver streaming depuis pg-primary.cloudshop-db.svc.cluster.local:5432. CREATE TABLE/INSERT 0 1 après bootstrap, marqueur CLOUDSHOP-8031dd10907f895f identique Primary/Standby, REPLICATION_DATA_PASS. top Primary 19m/31Mi, métrique Standby non disponible au relevé ; hôte 1.9Gi used/5.9Gi available, swap 974Mi/0 used, disque 8.0G used/85G avail. Réplication physique asynchrone réelle validée à faible charge, pas failover, HA hôte, mesure de lag ou pic, reset/replay non testés. Préserver les deux DB et CloudShop.
[PROPOSAL/PREPARED] ADV-03a : installer Argo CD non-HA v3.6.3 dans ENV-01 cloudshop-k8s, pour mesurer charge cumulée et préparer T02-H, plutôt que réutiliser ENV-02 non auditée. Version fixée d'après releases officielles https://github.com/argoproj/argo-cd/releases ; manifeste https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.3/manifests/install.yaml ; documentation https://argo-cd.readthedocs.io/en/stable/getting_started/ . Installer namespace argocd seulement si absent et CRD argoproj.io absentes, marge RAM disponible >=3Gi (garde-fou proposé, non minimum officiel), pas d'exposition externe ni accès Git privé à ce stade ; pas de force-conflicts. Snapshot déjà déclaré avant ADV-02, restauration non testée ; installation crée ressources cluster-scoped/RBAC, exclusivement lab. Ensuite AppProject restreint + dépôt démo lecture seule dédié, commit→sync→app ; aucune clé existante copiée sans validation. Aucun PASS GitOps anticipé. P4/P5/P6 restent ouverts.
