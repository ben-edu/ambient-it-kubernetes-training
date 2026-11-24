# ENV-01 — essais Kubernetes et capacité
[PREPARED 24/11/2026] Aucun cluster créé ni test exécuté dans cette étape documentaire. J1-AM conception initiale complète ; priorité essais nouveaux et dimensionnement avant 30/11. Références : [stratégie cluster](../docs/architecture/CLUSTER_BUILD_STRATEGY.md), [dimensionnement](../docs/architecture/RESOURCE_SIZING.md), [plan J1](../labs/day-01/PLAN.md), [plan J3](../labs/day-03/PLAN.md), [preuves Docker](CLOUDSHOP_ENV01.md). ENV-01 exclusivement, aucune production. Backup déclaré, restauration non testée.

## K3D-00 — état de départ en lecture seule (NEXT)
But : vérifier état actuel, versions, marge mémoire/disque, absence de cluster et ports candidats avant toute écriture. Réutiliser la VM existante, garder CloudShop, réseau de replay, registre et sauvegardes. Ne pas interroger le contexte Kubernetes par défaut, ne pas afficher kubeconfig ou identifiants. Le contrôle Docker impose socket local rootful déjà attendu ; si divergence, arrêter et examiner.
```bash
date -Is
nproc
free -h
df -h /
k3d version
kubectl version --client
systemctl is-active k3s k3s-agent || true
if [ -z "${DOCKER_HOST:-}" ] && [ "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" = "unix:///var/run/docker.sock" ]; then
  docker version --format 'Client={{.Client.Version}} Server={{.Server.Version}}'
  k3d cluster list
  docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}'
  docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}'
  ss -lntH 'sport = :16443 or sport = :18083'
else
  echo 'STOP: Docker endpoint non confirme local'
fi
```
Attendu (non observé) : ENV-01 identifiée par l'opérateur, K3s natif inactif, k3d sans cluster, Docker local accessible, ports candidats 16443 (API) et 18083 (futur port-forward) libres, conteneurs Docker historiques actifs selon dernier état. Ces ports sont candidats, pas des allocations définitives. Toute divergence sera examinée. CPU/RAM instantanés ne constituent pas un pic. Sorties expurgées, aucune mutation ni rollback nécessaire. 

## Ensuite (PROPOSAL, pas d'ordre d'exécution)
1. K3D-01 : vérifier capacité/rollback, version/image et options k3d disponibles ; cluster isolé 1 server + 2 agents, API loopback, kubeconfig dédié sans changement de contexte global. Chronométrer création, Node Ready, empreinte hôte et disque (PERF-01/03). Arrêter si pression ressources.
2. K3D-02 : import contrôlé CloudShop dans les nodes (ne pas utiliser le loopback hôte comme registre node), deployment/service, placement sur nodes distincts, replicas, curl et récupération Pod ; PERF-02. Distinguer nodes conteneurisés de VM physiques.
3. P4/P5 : essais ciblés GitOps, PVC et DB réellement répliquée, Fluentd, Prometheus, Grafana, OTel Operator + trace ; sélectionner versions compatibles, mesurer charge cumulative et par phase, vérifier marge et point de retour avant chaque installation lourde. Ne pas installer toutes les piles sur ENV-01 2 vCPU/7.8 GiB sans mesures et accord. ENV-02 séparée non auditée.
4. P6 : mesure des pics, espace, durée et reset, simulation 4 stagiaires si capacité disponible, confirmer accès et ressources avec Ambient IT ; aucune taille finale avant preuves. J1-PM conception peut avancer en parallèle sur résultats acquis ; aucun résultat fictif.
