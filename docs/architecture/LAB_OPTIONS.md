# Architecture — participant labs and alternatives

Status: [DECISION 26/11/2026] DaaS master + provider clones is now the design basis; final clone provisioning remains open. Earlier options below are historical comparisons. See [ADR](../decisions/ADR-DAAS-2026-11-26.md).

## Constraints
- 4 participants as of 2026-11-23. One independent environment each and a teacher lab are preferred.
- Remote 3-day session; lab isolation, reset and network access matter more than mimicking a full production platform.
- Official syllabus includes multi-machine deployment, DaemonSet, storage and observability.
- Ambient IT offered VM resources, but hasn't specified hypervisor, OS, access paths or quota.

## A — 4 learner Linux VMs + 1 stronger teacher VM (current preference)
- Each learner VM: Docker plus `k3d` cluster to **test**, perhaps a separate native K3s cluster only if necessary.
- The teacher VM: complex demos and disposable multi-node topology for Day 3.
- Pros: per-learner sudo access, independence, straightforward snapshot/reset, little hypervisor management.
- Cons: logical k3d nodes share one VM host; simulated node failure does **not** prove independent hardware-level HA.

## B — one Proxmox or equivalent hypervisor host
- Allows creation of many real guest VMs, templates, multiple network topologies and independent guest-node failures.
- Requires hypervisor administrative access, resource reservations, and extra setup.
- If Proxmox is itself a VM, **nested virtualization** requires confirmed host support; don't assume normal VM privileges suffice.
- Do not request merely because Proxmox is familiar: first establish a test that requires it.

## C — shared cluster with Namespace per student
- Cheaper but cluster-scoped operations, RBAC, quota and mistakes complicate isolation.
- Not preferred for cluster-install and global management exercises.

## Resource and fault model
| Task | Single node | Multi-node k3d on one VM | Multiple independent VM nodes |
|---|---|---|---|
| Pod/Deployment/Service/ConfigMap/Secret | yes | yes | yes |
| Replica count and rolling updates | yes | yes | yes |
| DaemonSet and scheduling distribution | partial | yes | yes |
| Fail one logical node | no | yes, logical | yes, guest |
| Lose physical host without outage | no | no | only with independent physical hosts |
| Persistent local-path PV | yes, local only | yes, limits | yes, limits |
| True replicated PostgreSQL | needs replication setup | needs replication setup | needs replication setup |
| Argo CD / Prometheus / Grafana | yes if resources fit | yes if resources fit | yes if resources fit |

## Decision
**ADR-0001 remains PROPOSED.** Start with option A for testing. Ask for an actual hypervisor only if measured pedagogical requirements need guest-node isolation. Never imply that a StatefulSet alone creates database replication.


[DECISION 26/11/2026] Sur information du formateur (message Pascal, état DaaS communiqué, pas d'audit connecteur), nouvelle base proposée ENV-03 : master Ubuntu 24.04.5 LTS, KVM, 6 vCPU / 16 GB RAM / 96 GB stockage par stagiaire ; sudo et SSH déclarés OK, Docker/k3d/kubectl/Git/curl/Helm absents, DNS download.docker.com OK, HTTPS non testé. Pascal propose préparation d'une VM maître puis clones par apprenant. Ce choix remplace l'hypothèse Debian/Proxmox et anciennes tailles comme cible fournisseur, sans supprimer historique ENV-01. Nombre final, conservation VM formateur, accès nominatif, isolation, méthode clone et snapshot/restore à confirmer avec Pascal. Aucun identifiant de connexion, mot de passe, IP privée ni secret stocké. Aucun message envoyé.
[PREPARED] ENV03-00 : sur la console DaaS de la VM maître, contrôle read-only OS/architecture/CPU/RAM/disque, virtualisation, présence outils, HTTPS sortant via Python stdlib (TLS vérifié, délai borné, registry HTTP401 attendu). Si Python absent, signaler ; pas d'installation avant preuve. Puis préparer bootstrap Ubuntu 24.04 versionné, installer une seule fois outils et pack lab expurgé, précharger images si utile, tester sur master/clone pilote. Template de départ sans cluster actif, sans clés privées, kubeconfig, token, secrets, corrigés ni clone repo privé ; clones avec identités et accès propres sous contrôle Pascal. Conserver création cluster et exercices CLASS. Test restauration/reset et accès élève sur clone pilote ; pas de nettoyage destructif ni changement SSH/réseau sans accord. Reprendre conception J1-PM dès base fonctionnelle, lacunes fonctionnelles intégrées aux demi-journées, pas de répétition intégrale ENV-01.
