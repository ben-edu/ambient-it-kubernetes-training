# Rectificatif infrastructure Ambient IT — accès à un pool Proxmox existant

**25/11/2026 — PROPOSAL, pas encore envoyé.**
Le besoin de l'utilisateur n'est **pas** un serveur physique Proxmox à administrer globalement : c'est **un compte avec droits de gestion des VM dans un pool dédié sur un Proxmox qu'Ambient IT possède déjà, si disponible**. Ce scénario avait été omis dans la première comparaison ; il devient l'option à demander en priorité.

## Priorité 1 — pool de VM Proxmox administrable
- Accès web nominatif sécurisé (idéalement VPN/SSO), restreint au pool de formation, **pas root ni permission globale sur l'hyperviseur**.
- Droits de **création/clonage, configuration CPU/RAM/disque/réseau, démarrage, arrêt, console, snapshot et restauration** des VM du pool ; template Debian 12 utilisable ; stockage et réseau autorisés. Vérifier avec l'administrateur Proxmox les droits sur le template source, les VM cibles, le datastore et le bridge/VNet. Proxmox RBAC permet l'allocation de droits par chemin/pool.
- Quota de référence **24 vCPU alloués, 72 Gio RAM, 560 Go SSD** (4× VM stagiaire 4 vCPU/12 Gio/100 Go et 1× VM formateur 8 vCPU/24 Gio/160 Go). C'est un dimensionnement proposé et non mesuré pour la charge J2/J3.
- Les 5 postes restent la topologie de base. Possibilité de créer d'autres petits invités pour démo sous quota, **sans prétendre à un nombre illimité** ; SSH/sudo, réseau privé entre VM, accès Internet (images Kubernetes), snapshots et resets requis.

## Priorité 2 — cinq VM préprovisionnées si pas de Proxmox/délégation
Garder 4 VM stagiaires + 1 VM formateur avec les mêmes spécifications, droits SSH/sudo, Docker/k3d/kubectl, accès sortant et possibilité de réinitialisation via Ambient IT. Ne **pas** exiger l'installation d'un nouveau Proxmox, un hôte dédié ou une virtualisation imbriquée.

## Question technique essentielle à Aurélia
« Disposez-vous déjà d'une infrastructure Proxmox sur laquelle il serait possible de me déléguer la gestion d'un pool de VM dédié à la formation (création, clonage, snapshots, restauration) ? Sinon, votre proposition initiale de cinq VM préprovisionnées me conviendra. »

**Sources :** https://github.com/proxmox/pve-docs/blob/master/pveum.adoc (droits VM.Allocate, VM.Clone, VM.Snapshot, VM.Config.*, Datastore.AllocateSpace, réseau selon version et configuration), https://pve.proxmox.com/pve-docs/ . 
**Référence initiale, remplacée pour la préférence :** [VM_REQUEST_2026-11-25.md](VM_REQUEST_2026-11-25.md).
