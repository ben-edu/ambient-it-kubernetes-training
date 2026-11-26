# Inventory baseline — separated lab environments

Date of observed baseline: 2026-11-23. Source: command output from instructor, not a live connector scan.

## ENV-01: isolated K3s VM [OBSERVED]
- Debian GNU/Linux 12 Bookworm, kernel 6.1.0-52-amd64.
- One node Ready, control-plane. K3s version `v1.36.3+k3s1`; containerd `2.3.2-k3s2`.
- CPU: **2 vCPU**. RAM: **7.8 GiB total; 5.6 GiB available at sampling**.
- Root filesystem: 97 GB total, **87 GB free**. Swap ~974 MiB.
- StorageClass: `local-path` default, Rancher provisioner, reclaim `Delete`, `WaitForFirstConsumer`, volume expansion false.
- Visible: Argo CD components (namespace `argocd`), Traefik, CoreDNS, metrics-server, demo workloads. Recent restarts observed; do not infer root cause without testing.
- No storage replication nor host-failure tolerance demonstrated. Local-path PVC is not a distributed storage system.
- No CPU/memory load test nor snapshot recovery has been performed.

## ENV-01 : nouveau point de lecture seule [OBSERVED] — 2026-11-23 13:34 CET
- VM QEMU/KVM x86-64, Debian 12, noyau `6.1.0-52-amd64`.
- 2 vCPU, mémoire **7.8 GiB / 5.3 GiB available** ; swap 974 MiB non utilisé.
- Partition racine 97 GB total / **87 GB libres** (7 % occupés).
- **Docker absent**, service inactive ; **k3d absent** ; `kubectl` présent ; K3s service active, unique Node Ready v1.36.3+k3s1.
- [USER STATED] VM de laboratoire sans données importantes et **backup déjà pris** ; le formateur autorise son réemploi pour Docker/k3d. La restauration n'a pas été testée ni chronométrée.
- [OPEN] Temps d'installation Docker/k3d, charge réelle des TP et rollback mesuré.
- Source de preuve expurgée : [préflight ENV-01](../../tests/PREFLIGHT_ENV01_2026-11-23.md). Machine ID et nom d'hôte non stockés.

## ENV-02: separate Argo CD VM [USER STATED]
- Instructor reports another isolated VM with Argo CD installed.
- OS, RAM, CPU, cluster target and installed method unknown.
- **Do not assume** ENV-02 connects to ENV-01; Argo CD pods also appeared on ENV-01, possibly a separate installation.
- Audit read-only before any modification.

## Production
- Explicitly separate from training lab. No production HAProxy, Harbor, Jenkins, domains, credentials or k8s API should be used by default.
- Internal IPs omitted here deliberately.

## Outstanding inventory
- Which hypervisor hosts the lab VMs? Is a snapshot/restore procedure available?
- Resources of ENV-02; what cluster does its Argo CD manage?
- Docker/k3d/Helm versions, networking, firewall, egress, disk performance?
- Capacity for isolated participant VMs if hosted locally?
- Ambient IT capacity, network access and snapshots have not been confirmed.

Next: `infrastructure/PREFLIGHT_READONLY.md`.

[USER STATED 26/11] Snapshot ENV-01 pris avec succès après ADV-01 et avant essais PostgreSQL/observabilité. Nom effectif non vérifié ; aucune restauration testée ni chronométrée.
