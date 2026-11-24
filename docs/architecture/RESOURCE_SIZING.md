# VM resource sizing — unvalidated hypothesis

**NOT measured.** This is a design starting point, not a quote or final request to Matthias.

| Role | Count | vCPU each | RAM each | SSD each | Allocated totals |
|---|---:|---:|---:|---:|---|
| Learner | 4 | 4 | 12 GiB | 100 GB | 16 vCPU / 48 GiB / 400 GB |
| Instructor | 1 | 8 | 24 GiB | 160 GB | 8 vCPU / 24 GiB / 160 GB |
| TOTAL | 5 | | | | **24 vCPU / 72 GiB / 560 GB** |

Alternative student footprint 4 vCPU / 8 GiB / 80 GB may be possible if advanced tools are staged and not run simultaneously; measuring is mandatory. Virtual CPU allocations are **not** physical core counts.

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
