# VM resource sizing — unvalidated hypothesis

**NOT measured.** This is a design starting point, not a quote or final request to Matthias.

| Role | Count | vCPU each | RAM each | SSD each | Allocated totals |
|---|---:|---:|---:|---:|---|
| Learner | 4 | 4 | 12 GiB | 100 GB | 16 vCPU / 48 GiB / 400 GB |
| Instructor | 1 | 8 | 24 GiB | 160 GB | 8 vCPU / 24 GiB / 160 GB |
| TOTAL | 5 | | | | **24 vCPU / 72 GiB / 560 GB** |

Alternative student footprint 4 vCPU / 8 GiB / 80 GB may be possible if advanced tools are staged and not run simultaneously; measuring is mandatory. Virtual CPU allocations are **not** physical core counts.

## Point de décision du 25/11/2026 — demande à Aurélia [PROPOSAL]
- Conserver l'option **4 VM stagiaires + 1 VM formateur** et le tableau ci-dessus pour la **demande initiale** ; cette proposition ne prétend ni à un benchmark final ni à une validation fournisseur. Demande reçue d'Aurélia GOOLJAR pour les 5 spécifications.
- Choix proposé : 4 × (4 vCPU / 12 Gio / 100 Go SSD) et 1 × (8 vCPU / 24 Gio / 160 Go SSD) = **24 vCPU alloués, 72 Gio RAM, 560 Go SSD**. Debian 12 amd64, SSH/sudo, Docker/kubectl/k3d, Internet sortant, snapshots/reset et accès distant.
- Les TP Kubernetes k3d multi-nœuds **ne requièrent pas Proxmox par apprenant** ; chaque VM suffit. Par contre, trois nœuds k3d sur une VM ne démontrent pas trois hôtes de panne indépendants. Une démo littérale « plusieurs VM » peut nécessiter 2–3 guests ponctuels ; demander **la faisabilité en option**, sans bloquer les 5 VM.
- Variante Proxmox uniquement si environnement bare-metal existant, déjà administrable et doté de capacité suffisante ; **un Proxmox lui-même virtualisé exige nested KVM autorisé**, ainsi qu'accès réseau/bridge et privilèges. Ne pas exiger de Proxmox juste par commodité.
- [OBSERVED] Un cluster k3d 1 server + 2 agents a été créé sur ENV-01 2 vCPU / 7.8 Gio, 3 nœuds Ready en 69.589 s, ressources hôte modestes à faible charge après stabilisation. Ce résultat ne valide PAS les stacks lourdes J2/J3 et 4 apprenants simultanés.
- Justification, preuve, conditions de déploiement : [VM_REQUEST_2026-11-25.md](VM_REQUEST_2026-11-25.md).

## Test matrix before request
1. PERF-01: clean Linux + Docker + K3s/k3d startup footprint.
2. PERF-02: demo application with 3 replicas, internal service and load.
3. PERF-03: multi-node k3d (1 server + 2 agents) idle and active memory.
4. PERF-04: Argo CD sync application, CPU/RAM spikes.
5. PERF-05: PostgreSQL/MongoDB plus PVC and reset/persistence.
6. PERF-06: Fluentd logs collection and log storage volume.
7. PERF-07: Prometheus + Grafana + OpenTelemetry Operator footprint.
8. PERF-08: 4 learners working simultaneously and teacher demo.
9. PERF-09: snapshot / restore duration and reliability.

Collect baseline, peak, CPU load, `kubectl top`, image download times, free disk, time to recovery. Leave tested headroom; do not specify percentage as an official requirement. A simple sum of vendor minimums does not replace the combined course workload.

## Requests after measurements
OS/template, SSH/sudo, isolated learner VM access, DNS/HTTPS outbound, allowed internal ports, snapshots/rebuild, possible guest-node virtualisation. Confirm Ambient IT can actually allocate the requested resources.

## Premières observations Kubernetes — ENV-01, 24/11/2026
[OBSERVED] Hôte 2 vCPU/7.8 GiB : avant cluster 622 MiB used, 7.1 GiB available, disque 3.1G used ; quatre conteneurs Docker existants. Après création k3d 1 server + 2 agents (69.589 s), trois Ready, 1.2 GiB used, 6.5 GiB available, disque 3.6G used, swap 0. Les cinq pods système étaient encore ContainerCreating. Mesures instantanées et arrondies, ni repos stabilisé ni pic. Aucune taille VM validée ; ne pas additionner métriques de nœuds logiques comme machines indépendantes. [Journal](../../tests/K3D_ENV01.md).

[OBSERVED 24/11] K3D-01b après ~4m40 d'âge nodes : tous composants système attendus disponibles, top nodes server 725Mi/46m, agents 191Mi/13m et 188Mi/11m ; Docker stats serverlb 6.238MiB, server 725.4, agents 190.8/188.6 MiB. Hôte 1.6GiB used/6.1GiB available, swap 0, disque 4.9G used/88G avail. Delta approximatif baseline ~1GiB RAM et ~1.8G disque ; instantané faible charge, ni pic ni mesure isolée des seuls composants. Les quatre conteneurs Docker précédents sont toujours actifs. Pas de dimensionnement final.

[OBSERVED 24/11] Après import 2 images vers 3 nodes (k3d rapporte succès 58.143s), hôte 1.6Gi used/6.1Gi available, swap 0, disque 5.4G used/87G libre. Delta arrondi ~0.5G vs K3D-01b ; pas mesure exacte du stockage des seules images ni pic. Contrôles k3s crictl/ctr échoués, présence indépendante à vérifier via API. Aucun dimensionnement final.

[OBSERVED 26/11] K3D-04a Catalogue 1 + Commandes 3 replicas Ready, 30 requêtes séquentielles réussies sur une seule instance ; hôte 1.8Gi used/6.0Gi available, swap 0, 5.4G used/87G avail. top pods affiche seulement Catalogue 20Mi/1m et Commandes initial 13Mi/1m, nouveaux pods non mesurés. Pas de somme totale, pas de pic ni preuve de dimensionnement. Écart avec mesure 24/11 non attribuable au seul scale (35h écoulées).

[OBSERVED 26/11] K3D-04b : trois endpoints prêts, 30 commandes synthétiques réussies réparties 9/12/9 ; top pods Catalogue 20Mi/1m, trois Commandes chacun 13Mi/1m, somme descriptive 59Mi/4m. Instantané des seuls pods applicatifs, pas charge maximale ni mesure hôte simultanée. Pas de dimensionnement final.

[OBSERVED 26/11] ADV-00 : 1.7Gi used/6.0Gi avail, swap 0, disque 5.4G used/87G avail, vmstat idle 96–97%, faible charge. Chaque node annonce 2 CPU/8131752Ki allocatable sur même VM, ne pas sommer. Aucun PVC et aucune stack lourde installée à cette observation ; snapshot actuel non confirmé.

[OBSERVED 26/11] ADV-01 StatefulSet léger avec PVC 1Gi Bound et emptyDir ; persistance après remplacement PASS. Hôte 1.8Gi used/6.0Gi avail, swap 0, disque 5.4G used/87G avail. 1Gi demandé ne signifie pas allocation physique réservée. Mesure instantanée sans DB ni observabilité, pas de pic ni sizing final. Point de retour actuel toujours à confirmer.


[OBSERVED 26/11/2026] ADV-02d EXECUTED_PASS : apply+rollout 14.320s, pg_basebackup 30903 kB et Base backup complete. Primary 10.42.1.8 agent-0, Standby 10.42.3.11 agent-1, deux Pods Ready 1/1 zéro restart ; PVC distincts 2Gi RWO local-path, PV Primary pvc-9cc880e1-75b8-4181-8922-3ce7caffa934 et Standby pvc-4c43f81b-953b-44eb-bd56-53064d337175. Assertions recovery f/t franchies selon poursuite du bloc ; pg_stat_replication cloudshop-standby streaming/async client 10.42.3.11, pg_stat_wal_receiver streaming depuis pg-primary.cloudshop-db.svc.cluster.local:5432. CREATE TABLE/INSERT 0 1 après bootstrap, marqueur CLOUDSHOP-8031dd10907f895f identique Primary/Standby, REPLICATION_DATA_PASS. top Primary 19m/31Mi, métrique Standby non disponible au relevé ; hôte 1.9Gi used/5.9Gi available, swap 974Mi/0 used, disque 8.0G used/85G avail. Réplication physique asynchrone réelle validée à faible charge, pas failover, HA hôte, mesure de lag ou pic, reset/replay non testés. Préserver les deux DB et CloudShop. Import image préalable : pull 22.352s ; correction amd64 sur trois nodes 25.408/18.879/27.855s ; disque 7.9G avant DB. Mesure hôte cumulative, aucune capacité finale validée.


[OBSERVED 26/11/2026] ADV-03a EXECUTED_PASS installation/disponibilité : apply+rollouts 161.231s ; sept Pods Argo CD Ready 1/1 Running, zéro restart, répartis sur trois nodes ; neuf Services ClusterIP dont controller headless, aucune exposition externe observée. CloudShop quatre Pods et PostgreSQL deux Pods Ready, mêmes noms/IP, zéro restart. top Argo partiel : application-controller 12m/24Mi, applicationset 1m/24Mi, notifications 1m/24Mi, repo-server 1m/25Mi, server 1m/43Mi (140Mi/16m pour cinq Pods seulement, Dex/Redis absents du relevé). PostgreSQL Primary 15m/34Mi, Standby 15m/15Mi. Hôte 2.3Gi used/5.5Gi available, swap 974Mi total/1Mi used, disque 12G used/81G avail ; vmstat idle 97/95/81%, wa 1/0/9%, si/so 0 (première ligne moyenne boot). Delta arrondi vs ADV-02d 0.4Gi RAM/4G disque, non isolé, aucun pic. SHA manifeste et image version effective non inclus dans extrait ; v3.6.3 était la cible du protocole, non vérifiée. Pas de GitOps ni sync démontrés.


[OBSERVED 26/11/2026] ADV-03c EXECUTED_PASS : namespace cloudshop-gitops, Secret repository dédié, AppProject et Application créés ; révision 70d6dfd50ce2437d1be3be759346b0ee83a65740 Synced Progressing puis Synced Healthy, rollout 10.592s, Deployment commandes 1/1 Ready, pod hqh82 agent-1 IP10.42.3.14 zéro restart, Service ClusterIP 10.43.73.56:8080. GITOPS_INITIAL_PASS. CloudShop 4 et DB 2 pods Ready sans restart. top sept Pods Argo : controller 1m/31Mi, applicationset 1m/26Mi, dex 1m/50Mi, notifications 1m/25Mi, redis 2m/9Mi, repo-server 6m/27Mi, server 1m/31Mi ; total instantané 13m/199Mi. Métrique nouveau workload indisponible. Hôte 2.6Gi used/5.1Gi available, swap 1Mi used, disque 12G used/81G avail. Pas de mesure de pic ni de changement Git post-bootstrap à cette preuve.


[OBSERVED 26/11/2026] ADV-03d EXECUTED_PASS : lecture seule, ancienne révision 70d6dfd Synced Healthy, nouvelle fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241 OutOfSync Healthy puis Synced Healthy, attente 55.908s (pas latence commit→sync). Deployment commandes 2/2 Ready Available, ancien hqh82 agent-1 IP10.42.3.14, nouveau v6hg8 agent-0 IP10.42.1.11, zéro restart, Service inchangé 10.43.73.56:8080, GITOPS_AUTO_SYNC_PASS. Aucun apply/scale/refresh manuel du workload. CloudShop 4 et PostgreSQL 2 pods Running Ready sans restart. top workload partiel 1m/13Mi ancien Pod seul ; hôte 2.6Gi used/5.1Gi available, swap 1Mi used, disque 12G used/81G avail. T02-H/J2-17 preuve fonctionnelle essentielle validée, pas gate pédagogique ni mesure pic/reset.


[OBSERVED 26/11/2026] ADV-04a EXECUTED_PASS : chemins CRI réels vérifiés agents 0/1 ; pull Fluentd v1.19.4-debian-1.0 amd64 17.551s, Docker ID/RepoDigest sha256:fb4e1deac4edad76800a2106a83dedbb36b4b5595062675b8e7076f21ccc26e6 ; import ctr trois nodes 20.437/17.400/24.905s, manifeste identique sha256:2e3494d3cccefb4a76fa3bc362e9e6332161c3cee84e43075da8735c62244033, 75.9MiB. Apply+rollouts 18.426s, 3 collectors Ready sur trois nodes et receiver Ready server-0, zéro restart, Service ClusterIP TCP24224. Deux HTTP404 intentionnels générés sur hqh82 agent-1 et v6hg8 agent-0 ; receiver contient les deux marqueurs logging-probe-1795694397-6d097195 avec suffixes pods et source_path, status404, durées app 2.25/0.15ms, FLUENTD_DISTRIBUTED_LOGS_PASS. top collectors 2m/75Mi,118m/78Mi,103m/79Mi et receiver91m/75Mi, somme descriptive 314m/307Mi. CloudShop 4 et DB 2 Pods Ready zéro restart. Hôte avant 2.6Gi used/5.2Gi available, disque12G used/81G avail ; après 2.9Gi used/4.8Gi available, swap1.5Mi used, disque13G used/80G avail. Preuve collecte centrale T02-E/T03-D, stockage stdout kubelet non durable, pas recherche avancée, ni charge soutenue/peak/reset.


[OBSERVED 26/11/2026] ADV-05a EXECUTED_PASS (API): namespace cloudshop-metrics et RBAC dédié créés, Prometheus/Grafana Ready 1/1 zéro restart, apply+rollout 210.040s, ClusterIP 10.43.145.24:9090 et 10.43.92.176:3000. Grafana agent-1 imageID sha256:982fa6bf18cc38280a30bf08c3b673486067d4805b25a9d4756688a689a993c7 ; Prometheus server-0 imageID sha256:aafa9d694e6a883c02db516d9f6e5b84e14195f49a2a6456a4cca815edda72b9. Trois jobs UP=1, sum(apiserver_request_total)=211662, argocd_app_info cloudshop-gitops autosync_enabled true, Synced Healthy Succeeded, dashboard CloudShop — Kubernetes et GitOps 3 panels, requête up via datasource Grafana réussie, PROMETHEUS_GRAFANA_API_PASS. top Grafana11m/71Mi, Prometheus7m/138Mi (18m/209Mi). CloudShop 4, DB 2, Fluentd 4 Ready sans restart, Argo Synced Healthy. Hôte avant 3.0Gi used/4.8Gi available, 13G used/80G avail ; après 3.3Gi used/4.5Gi available, swap3Mi used, 14G used/79G avail ; vmstat idle97/93/91%, si/so0 (première ligne moyenne boot). T03-E preuve fonctionnelle ; T03-F datasource/API validée, rendu navigateur encore ouvert. Pas de métriques métier ni de stockage durable, charge/pics/reset non prouvés.
