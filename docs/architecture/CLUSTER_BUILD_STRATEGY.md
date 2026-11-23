# Cluster build strategy — compréhension formateur, prototype et déroulé classe

Date : 2026-11-23
État : **[PROPOSAL] non validé par les tests**. Ce document ne change aucune infrastructure et ne fixe aucune ressource.

## Demande de départ
Le formateur veut d'abord **comprendre et exécuter lui-même** la création d'un cluster Kubernetes de bout en bout, sur son infrastructure de lab **distincte de la production**, avant de décider de ce qui sera effectué par les quatre stagiaires. Le prototype doit respecter le syllabus officiel Ambient IT, mesurer les coûts temps/CPU/RAM/disque/réseau et conduire à la spécification des VM de formation.

## Ancrage dans le syllabus
- [SOURCE] Annexe officielle 08/09/2026, jour 1 : « Créer un cluster : sur votre poste de travail, dans votre datacenter ou dans le cloud », « Architecture et composants », « Cycle de vie d'une requête kubectl », « Déployer une application sur plusieurs machines », exploration/exposition/scaling.
- [SOURCE] Prérequis techniques : machines virtuelles, client SSH, Docker déjà installé, Internet non restreint.
- [SOURCE] Aucune prescription de faire une installation manuelle complète de kubeadm, ni de créer trois environnements (local+datacenter+cloud), ni de créer des VM et installer Docker pendant les 21 heures.
- [PROPOSAL] Apprendre **plus** en répétition personnelle que ce que l'on fera installer aux stagiaires en classe.

## Concepts à distinguer
- **Hôte Proxmox/physical hypervisor** : porte les VM, pas un Node Kubernetes par définition.
- **VM Linux** : peut héberger un Node K3s natif, ou plusieurs Node logiques k3d basés sur Docker.
- **Cluster** : control plane et un ou plusieurs Node ; un cluster à Node unique est valide.
- **Namespace** : frontière de regroupement des objets dans un cluster existant ; n'est ni une VM, ni un autre cluster.
- **Deployment/ReplicaSet/Pods** : application et replicas orchestrés dans le cluster ; trois Pods ne prouvent pas trois machines.
- **k3d** : exécute des Node K3s dans des conteneurs Docker sur un hôte ; ne donne pas trois VM ni trois domaines de panne matérielle.
- **K3s multi-VM** : un K3s server + deux agents sur **trois VM différentes** ; permet de vérifier le déploiement sur plusieurs machines invitées, **sans prétendre à un control plane hautement disponible**.

## Deux prototypes successifs, pas une obligation de faire tout cela pendant le cours
### A. Création rapide k3d sur VM jetable
- [PROPOSAL] Après audit, isolement, sauvegarde et approbation explicite, disposer d'une VM Debian avec Docker, destinée seulement aux essais.
- Apprendre création d'un cluster k3d (1 server + 2 agents), connexion kubectl, observation des Node Ready, état des Pods système, déploiement d'une application, Service, DNS interne, replicas, nettoyage et recréation.
- Conserver preuve que les Node sont des conteneurs sur **un seul hôte VM**. Mesurer durée et ressources.
- Attention : la création k3d peut modifier le kubeconfig et le contexte par défaut ; éviter toute confusion avec le contexte du K3s existant (préparer KUBECONFIG isolé).
- [OPEN] Version k3d compatible, restrictions de VM, Docker présent et mémoire disponible à vérifier avant commandes d'écriture.

### B. Installation réseau K3s native entre plusieurs VM
- [PROPOSAL] Si ressources et séparation réseau le permettent, provisionner **trois VM de test indépendantes** dans une zone de lab, **pas** sur les K3s/Argo CD existants et pas dans le cluster de production.
- Une VM = K3s server/control plane ; deux VM = K3s agents/workers ; valider la liaison, Node Ready, scheduling multi-VM, Services, coupure d'un agent et restauration, sans revendiquer une vraie HA du control plane.
- Avant toute opération : vérifier Proxmox/hyperviseur, capacité et répartition, VLAN/bridge, IP/CIDR/CNI et pare-feu, absence de collision prod, snapshots/restauration, droits et versions.
- Ne pas enregistrer les tokens de jonction, kubeconfig ni IP privés dans Git.
- [OPEN] La présence de trois VM de test disponibles n'est pas encore établie ; il s'agit d'une **proposition conditionnelle**, pas d'un ordre de créer maintenant.

## Conséquence pédagogique pour 4 stagiaires
- [PROPOSAL] Quatre VM d'étudiants séparées, chacune pouvant créer son k3d de manière reproductible après validation, avec un environnement stable/retour arrière.
- [PROPOSAL] Démo instructeur du vrai multi-VM K3s pour le thème « plusieurs machines » si l'environnement l'autorise.
- [PROPOSAL] Les dépendances préinstallées (Linux/SSH/Docker, images préchargées, scripts/manifests préparés) évitent de consacrer la session aux installations système ; les manipulations officiellement demandées restent observables en direct.
- **Ne pas supposer** que cinq VM au total suffiront pour un vrai lab de trois VM distinctes de démonstration ; si celui-ci est retenu, préciser l'origine de la capacité supplémentaire ou choisir une démo préparée. Aucun chiffrage final avant mesures.
- [OPEN] K3d vs autre solution, états préprovisionnés et séquence des clusters restent à valider en environnement réel.

## Preuves de test attendues
1. Lecture seule : OS, hyperviseur, CPU/RAM/disque, versions, réseaux, contextes Kubernetes, état de la VM K3s existante et de l'ENV-02 Argo CD.
2. Point de retour : ID snapshot, test de restauration sur copie, aucune exposition prod.
3. Création k3d : Node Ready, vérification Pod/Service, horodatage et métriques avant/après, suppression/recréation sur VM jetable.
4. K3s multi-VM si justifié : Node Ready sur trois VM, Pod sur **au moins deux VM distinctes**, DNS/Service, panne d'un agent, restauration.
5. Journaliser erreurs et durée « installation / manipulation / diagnostic / reset » ; un résultat PASS seulement avec sorties expurgées, versions et date.
6. Après répétition libre, rejouer les protocoles chronométrés avec conditions de stagiaire ; seulement ensuite figer support, temps et tailles VM.

## Cadre de temps
- 3 jours x 7 h = **21 h** ; pédagogie **60 % pratique = 12 h 36** et **40 % théorie = 8 h 24** à l'échelle de la session.
- Le temps d'apprentissage personnel du formateur **n'est pas** borné par le temps de cours.
- [PROPOSAL] Tester la création de cluster avec budget de séance d'environ 30–45 min (simple hypothèse), raccourcir/réorganiser après mesure de quatre apprenants ; prévoir plan B préprovisionné et correction de l'échec.
- La densité des jours 2 et 3 interdit de réserver toutes les séances à l'installation d'outils ; conserver toutes les rubriques officielles et préciser TP/DEMO/CONCEPT avec preuve réelle.

## Séquence immédiate et gate
1. **Aucun nouveau cluster pour l'instant.** Reprendre P1 : `infrastructure/PREFLIGHT_READONLY.md` sur ENV-01 puis ENV-02 ; identifier le contexte et les snapshots sans publier de secrets.
2. Demander et vérifier l'isolation/capacité des hôtes qui pourraient recevoir une **nouvelle VM jetable**.
3. Après validation rollback : prototyper A puis B si utile, mettre les tests et le suivi dans `tests/`.
4. Garder `ROADMAP.md` à P1 IN PROGRESS et aucun test à EXECUTED_PASS jusqu'aux preuves réelles.

## Références techniques (complémentaires, non contractuelles)
- K3d https://k3d.io/stable/
- Gestion kubeconfig k3d https://k3d.io/stable/usage/kubeconfig/
- Guide K3s https://docs.k3s.io/quick-start
- Composants Kubernetes https://kubernetes.io/docs/concepts/overview/components/
