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


## ENV-03 — Ambient IT DaaS master (26/11/2026)
[DECISION 26/11/2026] Sur information du formateur (message Pascal, état DaaS communiqué, pas d'audit connecteur), nouvelle base proposée ENV-03 : master Ubuntu 24.04.5 LTS, KVM, 6 vCPU / 16 GB RAM / 96 GB stockage par stagiaire ; sudo et SSH déclarés OK, Docker/k3d/kubectl/Git/curl/Helm absents, DNS download.docker.com OK, HTTPS non testé. Pascal propose préparation d'une VM maître puis clones par apprenant. Ce choix remplace l'hypothèse Debian/Proxmox et anciennes tailles comme cible fournisseur, sans supprimer historique ENV-01. Nombre final, conservation VM formateur, accès nominatif, isolation, méthode clone et snapshot/restore à confirmer avec Pascal. Aucun identifiant de connexion, mot de passe, IP privée ni secret stocké. Aucun message envoyé.
[PREPARED] ENV03-00 : sur la console DaaS de la VM maître, contrôle read-only OS/architecture/CPU/RAM/disque, virtualisation, présence outils, HTTPS sortant via Python stdlib (TLS vérifié, délai borné, registry HTTP401 attendu). Si Python absent, signaler ; pas d'installation avant preuve. Puis préparer bootstrap Ubuntu 24.04 versionné, installer une seule fois outils et pack lab expurgé, précharger images si utile, tester sur master/clone pilote. Template de départ sans cluster actif, sans clés privées, kubeconfig, token, secrets, corrigés ni clone repo privé ; clones avec identités et accès propres sous contrôle Pascal. Conserver création cluster et exercices CLASS. Test restauration/reset et accès élève sur clone pilote ; pas de nettoyage destructif ni changement SSH/réseau sans accord. Reprendre conception J1-PM dès base fonctionnelle, lacunes fonctionnelles intégrées aux demi-journées, pas de répétition intégrale ENV-01.


[OBSERVED 26/11/2026] ENV03-00 EXECUTED_PASS : Ubuntu 24.04.5 LTS x86_64 KVM, 6 vCPU, RAM 15Gi affichés/14Gi disponibles, swap4Gi non utilisé, racine95G/14G utilisés/78G libres. Docker/k3d/kubectl/Git/curl/Helm absents, Python3 présent. HTTPS Docker APT, GitHub public, Kubernetes download, Ubuntu archive HTTP200 ; Docker Hub et GHCR HTTP401 attendu. DAAS_HTTPS_PREFLIGHT_PASS. Aucun secret, hostname ou IP enregistré. Pull réel et sudo à vérifier à l'exécution.


[OBSERVED 26/11/2026] ENV03-01 EXECUTED_PASS (recovery ciblé sur la VM maître DaaS) : DOCKER_SERVER=29.10.0 ; paquets containerd.io 2.4.2-4~ubuntu.24.04~noble, docker-buildx-plugin 0.39.1-1~ubuntu.24.04~noble, docker-compose-plugin 5.8.0-1~ubuntu.24.04~noble, docker-ce/cli 5:29.10.0-1~ubuntu.24.04~noble. k3d v5.9.0 (version K3s par défaut annoncée v1.35.5-k3s1), kubectl client v1.36.6 / Kustomize v5.8.1, Git 2.43.0. SHA256 k3d et kubectl : « Réussi ». `sudo docker run --rm hello-world` a tiré l'image amd64 et exécuté le conteneur (« Hello from Docker! »). `sudo k3d cluster list` ne montre aucune entrée (seulement l'en-tête) : aucun cluster créé. RAM 15Gi total / 14Gi disponibles ; swap 4Gi / 0 utilisé ; racine 95G / 14G utilisés / 77G disponibles (16%). `sudo usermod -aG docker ambient-user` exécuté par recovery, mais `id -nG` dans la session courante n'affiche pas encore docker : groupe effectif dans une nouvelle session et test Docker sans sudo restent À VÉRIFIER. Helm non installé/non vérifié dans ce recovery. Aucun secret, clé, hostname ou IP consigné. La preuve ENV03-01 confirme l'installation de base, pas encore la préparation du pack CloudShop, le cluster temporaire, le reset, les clones ou l'accès stagiaire.


[OBSERVED 26/11/2026] ENV03-01b EXECUTED_PASS : newgrp docker, id -nG affiche docker, docker run --rm hello-world sans sudo réussi, k3d cluster list sans sudo affiche seulement en-tête. Installation base complète ; groupe persistant confirmé auparavant par getent. Nouvelle session utilisateur après clonage devra reprendre groupe docker. Aucun cluster.


[OBSERVED 26/11/2026] ENV03-02 EXECUTED_PASS : exécution python3 install-daas-lab-initial.py sur VM maître Ubuntu DaaS, LAB_FILES_VERIFIED=18, LAB_PATH=/home/ambient-user/cloudshop-lab, DAAS_LAB_INITIAL_PACK_PASS. Aucun cluster ni déploiement créé par cet installateur. Pack technique initial transféré, pas pack final.


[OBSERVED 26/11/2026] ENV03-03 EXECUTED_PASS après correction parsing YAML : DAAS_IMAGE_CACHE_PASS, IMAGES_VERIFIED=19 (15 upstream + 4 builds CloudShop amd64). Cache Docker hôte : 20 images au total incluant hello-world, 4.857GB, 0 conteneur, 0 volume, build cache185.4MB. RAM15Gi total/1.7Gi used/13Gi available, swap4Gi/0 utilisé, disque95G/19G used/72G avail. Dernier build commandes1.1 0.707s. IDs CloudShop monolith1.0 sha256:847790c0867d2da9526e7bd650dbc06a59dec39e65b5036222534d20d8b7f7b3, catalogue1.0 sha256:d95a2840a1eac52ece461f4e04cb559eb8a290db24af5aefc841a2c3f3ef8f46, commandes1.0 sha256:1e9f53a1b8bcdfab907f05716e0faef564ff1074527d489826b6caabd115d699, commandes1.1 sha256:f7af91bc574692734a6c4c03867339f2839485d6c4ac8b4c052ade8aeb025569. IDs PostgreSQL/Fluentd/Prometheus/Grafana concordent ENV-01 ; versions.lock.json local produit, digest repo non communiqué dans sortie (ne pas inventer). Aucun cluster/volume, pas de preuve exécution applicative ni import node store Ubuntu.


[OBSERVED 26/11/2026] ENV03-04a EXECUTED_PASS après reprise HTTP : extrait final fourni par le formateur, DAAS_OTEL_OPERATOR_READY_PASS puis DAAS_SMOKE_PASS. Les assertions précédentes CloudShop HTTP, réplication async, GitOps HTTPS à révision épinglée et trois targets Prometheus/Grafana ont été franchies selon la logique du script de reprise (marqueurs intermédiaires non inclus dans extrait, valeurs précises non enregistrées). Cause du refus HTTP initial non prouvée. 3 nodes Ready v1.35.5+k3s1, 24 Pods lab Running 1/1 zéro restart, dont 7 Argo, 3 cert-manager, 2 DB, 2 GitOps, 4 Fluentd, 2 metrics, 1 collector, 2 CloudShop, 1 operator. Deux PVC DB distincts 2Gi RWO local-path Bound. Jobs Traefik Completed, 2 restarts pour helm-install-traefik, cause non établie. Certificat OTel prêt, CRD établie, collector rollout OK. top nodes instantané agent0 104m/762Mi, agent1 433m/912Mi, server0 1160m/2056Mi ; hôte 15Gi total/4.1Gi used/11Gi available, swap 384Ki/4Gi, disque 95G/34G used/58G available. Âge cluster ~9m17s (pas durée exacte de smoke). Taille DaaS 6vCPU/16GB/96GB cohérente pour charge observée, pas de test saturation, simultanéité clones, navigateur, restauration, ni traçage ou collecte logs de bout en bout revalidés ici. Ne pas répéter ENV-01 ; conserver son cluster. ENV03-04b reset reste à exécuter.


[OBSERVED 26/11/2026] ENV03-04b EXECUTED_PASS : `sg docker -c 'bash "$HOME/reset-daas-smoke.sh" --reset'` ; avant reset 3 nodes Ready, 2 PVC DB 2Gi Bound, Argo fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241 Synced Healthy. 4 conteneurs k3d uniquement, 13 volumes (12 anonymes et k3d-cloudshop-k8s-images). Suppression ciblée cluster/réseau en ~6s d'après journal k3d, suppression kubeconfig smoke. Après reset trois manifests SHA256 OK, LAB_FILES_VERIFIED=18, IMAGES_VERIFIED=19, 0 cluster/0 conteneur/0 volume, réseau et port16443 libres selon assertions. Docker 22 images total 4.998GB, build cache185.4MB, RAM 15Gi total/1.6Gi used/14Gi available, swap384Ki/4Gi, disque95G/19G used/72G available. DAAS_GOLDEN_RESET_PASS. Aucun prune. Cache hôte conservé, pas d'inventaire exhaustif credentials hors chemins smoke. Base technique prête pour clone pilote, pas validation finale formation.
