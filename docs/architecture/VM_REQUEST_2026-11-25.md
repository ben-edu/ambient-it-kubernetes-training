# Ambient IT — demande d'infrastructure 7–9 décembre 2026 (proposition de réponse à Aurélia)

**Archive du 25/11/2026. Statut : [PROPOSAL] historique, remplacée pour la conception par [ADR DaaS 26/11](../decisions/ADR-DAAS-2026-11-26.md).**
**Source de besoin :** annexe officielle « Formation Kubernetes » v08/09/2026, 21 heures, 4 stagiaires connus au 23/11, Docker déjà installé et machines virtuelles accessibles par SSH parmi les prérequis techniques ; programme exige notamment « Créer un cluster » (J1), « Déployer une application sur plusieurs machines » (J1), Argo CD (J2), StatefulSet et MongoDB/PostgreSQL distribués, Fluentd, Prometheus, Grafana, OpenTelemetry Operator (J3). Message Aurélia GOOLJAR reçu/communiqué le 25/11 demandant les spécifications de 5 VM.

## Choix recommandé — 5 VM Linux indépendantes fournies par Ambient IT
| Rôle | Nombre | vCPU / VM | RAM / VM | SSD / VM | Total alloué |
|---|---:|---:|---:|---:|---|
| Apprenant | 4 | 4 | 12 Gio | 100 Go | 16 vCPU / 48 Gio / 400 Go |
| Formateur | 1 | 8 | 24 Gio | 160 Go | 8 vCPU / 24 Gio / 160 Go |
| Ensemble | 5 | | | | **24 vCPU / 72 Gio / 560 Go** |

**Hypothèses, pas minima constructeur ni dimensionnement validé en charge simultanée.** vCPU alloués ne sont pas des cœurs physiques dédiés ; mémoire et stockage indiqués sont **des allocations par VM**, pas le besoin précis d'un serveur physique. Possibilité de réduire les tailles si besoin **seulement après essai des charges avancées et coordination**.

**Image de base souhaitée :** Debian 12 amd64 (équivalent Linux validé acceptable après vérification) ; SSH nominatif indépendant avec sudo, Docker Engine, CLI kubectl et k3d installables / préinstallés ; connectivité sortante DNS, HTTPS, Docker Hub, GitHub, dépôts APT/images ; espace disque persistant, accès pour téléchargement images, possibilité de snapshot/réinitialisation par apprenant ; connexion distante fiabilisée (SSH, tunnels localement pour interfaces). Il faut **tester avant la séance** le tunnel SSH, un conteneur, un cluster k3d et la récupération après incident. Ne pas publier les APIs K8s, les ports d'administration Proxmox ou les secrets sur Internet.

Chaque VM apprenant peut héberger **un cluster k3d avec 1 serveur et 2 agents logiques dans Docker**, indépendamment des autres. La VM du formateur sert aux démonstrations, reprise et outils lourds. Les nœuds k3d sont des **conteneurs partageant le même noyau/hôte**, et ne correspondent pas à trois VM indépendantes ni à de la haute disponibilité physique.

**Option non bloquante à discuter** : capacité de provisionner à la demande 2–3 petites VM de laboratoire supplémentaires, **si la démonstration littérale sur plusieurs machines indépendantes est retenue**. Idée initiale par VM optionnelle : 2 vCPU, 4 Gio RAM, 40 Go SSD, même réseau privé, joignabilité SSH et ports K3s intra-lab (TCP 6443, UDP 8472, TCP 10250 selon CNI/rôles). Cela n'est pas nécessaire pour les exercices k3d de base ; ne pas l'inclure automatiquement dans la commande de 5 VM ni affirmer que ces machines sont absolument nécessaires.

## Proxmox à la place des 5 VM ?
- [PROPOSAL] **Pas la demande principale**. Proxmox apporte clones/templates, snapshots et création de guest VM à la demande, utiles pour un lab continu, mais ajoute administration hyperviseur, VLAN/NAT, profils d'accès, backups et point unique de panne du serveur.
- Si Ambient IT dispose **déjà** d'un Proxmox bare-metal, configuré, accessible de façon privée/sécurisée avec droits suffisants, on peut envisager cette variante. **Hypothèse à discuter** : hôte dédié d'ordre **12–16 cœurs CPU physiques, 96–128 Gio de RAM, 1 To NVMe/SSD**, à ajuster selon hyperviseur et simultanéité. Ce sont **des hypothèses d'architecture, pas des exigences officielles** ; on ne peut pas dériver exactement des vCPU alloués le nombre de cœurs physiques requis.
- Si « un Proxmox » signifie **une simple VM hébergeant Proxmox**, il faut vérifier le support explicite de **nested KVM / VT-x / AMD-V exposé aux invités**, et les limites de bridge/MAC/NAT et de performance chez l'hébergeur. Sans cette validation, ne pas substituer une VM Proxmox à 5 VM fonctionnelles.
- 5 VM **suffisent pour les TP courants sur k3d**, tandis qu'une topologie multi-VM réelle réclame soit des VM supplémentaires, soit une organisation de la démo sur des VM temporairement réaffectées et remises en état ; ne pas promettre « plusieurs machines physiques » via k3d seul.

## Évidence de la VM laboratoire personnelle — 24/11
- [OBSERVED] ENV-01 : **2 vCPU / 7.8 Gio RAM**, création du cluster k3d **1 server + 2 agents en 69.589 s**, 3 nœuds `Ready` ; état système disponible après stabilisation. RAM hôte **1.6 GiB used / 6.1 GiB available** (charge faible), disque après images **5.4 Go used** selon instantané (cf. [K3D_ENV01](../../tests/K3D_ENV01.md)).
- [OBSERVED] La présence des deux images sur les 3 nœuds a été confirmée par `Node.status.images` ; **ne prouve pas la charge complète applicative**. Aucun benchmark 4 apprenants en parallèle, observabilité complète ou base réellement répliquée n'était enregistré dans ces résultats.
- [OPEN] Rejouer jours 2/3, mesurer pics CPU/RAM/disque, durée de reset et accès simultanés. **Ces observations ne valident pas le sizing final**.

## Brouillon opérationnel proposé à Aurélia
Message bref : confirmer la préférence pour 5 VM, les tailles chiffrées, l'image Linux, Docker/SSH/sudo, sorties réseau et snapshots ; demander confirmation de la faisabilité et de la possibilité non bloquante d'ajouter des VM isolées pour une démonstration avancée. Ne pas demander un Proxmox non confirmé comme prérequis.

## Sources techniques externes
- K3d (nœuds K3s dans Docker) : https://k3d.io/stable/
- K3s networking requirements : https://docs.k3s.io/installation/requirements
- Proxmox system requirements & nested support : https://www.proxmox.com/en/products/proxmox-virtual-environment/requirements
- K3s high availability on multiple servers : https://docs.k3s.io/datastore/ha-embedded


## Actualisation 26/11
[DECISION 26/11/2026] Sur information du formateur (message Pascal, état DaaS communiqué, pas d'audit connecteur), nouvelle base proposée ENV-03 : master Ubuntu 24.04.5 LTS, KVM, 6 vCPU / 16 GB RAM / 96 GB stockage par stagiaire ; sudo et SSH déclarés OK, Docker/k3d/kubectl/Git/curl/Helm absents, DNS download.docker.com OK, HTTPS non testé. Pascal propose préparation d'une VM maître puis clones par apprenant. Ce choix remplace l'hypothèse Debian/Proxmox et anciennes tailles comme cible fournisseur, sans supprimer historique ENV-01. Nombre final, conservation VM formateur, accès nominatif, isolation, méthode clone et snapshot/restore à confirmer avec Pascal. Aucun identifiant de connexion, mot de passe, IP privée ni secret stocké. Aucun message envoyé.
[OBSERVED 26/11/2026] ADV-07a EXECUTED_PASS : ENV-01 2 vCPU/7.8 GiB, dix namespaces et 27 Pods lab Ready avant/après, UID/restarts inchangés. 4 clients logiques sur deux Pods GitOps, 120 succès chacun, 480/480 HTTP200 avec total5000, zéro erreur, 240 requêtes par Pod sur agents distincts, 62.028s, médiane3.2455ms, p95 6.767ms. Minimum MemAvailable3991.4MiB, swap max14.3MiB, CPU busy max échantillonné33.4% hors iowait, iowait max36.8% (premier échantillon ; cause non établie), disque libre min77.65GiB. DB cloudshop-standby streaming async avant/après, Argo Synced Healthy ; CUMULATIVE_LOAD_PASS. top final collector OTel1m/19Mi, operator2m/23Mi, Prometheus7m/124Mi, Grafana4m/105Mi, Argo controller2m/219Mi (variation vs mesure précédente), Fluentd 4 Pods 322Mi total. Échantillonnage limité ~2s ; pas saturation, pic absolu, quatre VM simultanées, installation parallèle ni restore. Charge HTTP de commandes simulées sans écriture PostgreSQL. Sizing initial désormais étayé pour charge testée, pas homologation fournisseur.
