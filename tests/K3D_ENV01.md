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

## K3D-00 — résultat observé
[OBSERVED] 24/11/2026 18:30:59 CET. 2 vCPU ; RAM 7.8 GiB total, 622 MiB used, 7.1 GiB available, swap 974 MiB inutilisée ; racine 97G/3.1G used/89G avail (4%). k3d 5.9.0 (K3s par défaut v1.35.5-k3s1), kubectl 1.36.6, Kustomize 5.8.1, Docker client/serveur 29.10.0. k3s et k3s-agent inactive ; contrôle socket local franchi, cluster list vide ; aucun listener affiché sur 16443/18083. Quatre conteneurs actifs, IDs courts : Catalogue 39fae9909871 (1.0, 18081, 16.31 MiB, CPU 0.01%), Commandes b6fb14828a02 (1.0, sans publication, 14.06 MiB, 0.01%), monolithe 8ad0126f92ef (1.0, 18080, 15.16 MiB, 0.00%), registre 0543784b64a2 (15000, 21.39 MiB, 0.00%). Total descriptif 66.92 MiB, pas un pic. K3D-00 EXECUTED_PASS sur les critères de lecture seule ; backup déclaré, restauration non testée. Aucune mutation. 

## K3D-01 — création du cluster (NEXT)
[PREPARED] Créer sur ENV-01 déjà dédiée et autorisée, garder les quatre conteneurs, sauvegardes et réseaux existants. Nom cloudshop-k8s, réseau k3d distinct, 1 server + 2 agents (nœuds logiques sur une VM), version explicite v1.35.5-k3s1, API loopback 16443, kubeconfig dédié hors Git. Aucun port public ni contexte global modifié. Conserver composants K3s par défaut pour observer leur empreinte ; ne pas installer de charge lourde. Vérifier les drapeaux de création avec documentation k3d https://k3d.io/v5.4.7/usage/commands/k3d_cluster_create/ (version doc antérieure, syntaxe locale à confirmer si erreur). 
```bash
(
  set -e
  umask 077
  test -z "${DOCKER_HOST:-}"
  test "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" = "unix:///var/run/docker.sock"
  test -z "$(k3d cluster list --no-headers)"
  test -z "$(ss -lntH 'sport = :16443')"
  test ! -e "$HOME/.cloudshop-kubeconfig"

  time k3d cluster create cloudshop-k8s \
    --servers 1 --agents 2 \
    --image rancher/k3s:v1.35.5-k3s1 \
    --api-port 127.0.0.1:16443 \
    --kubeconfig-update-default=false \
    --kubeconfig-switch-context=false \
    --wait --timeout 5m

  k3d kubeconfig get cloudshop-k8s > "$HOME/.cloudshop-kubeconfig"
  chmod 600 "$HOME/.cloudshop-kubeconfig"
  k3d cluster list
  kubectl --kubeconfig "$HOME/.cloudshop-kubeconfig" get nodes -o wide
  kubectl --kubeconfig "$HOME/.cloudshop-kubeconfig" get pods -A
  free -h
  df -h /
)
```
Attendu : 3 nœuds Ready (si encore NotReady attendre et diagnostiquer), pods système observés, temps de création réel, empreinte RAM/disque après création. Le temps de commande ne constitue pas preuve que toutes les charges système sont Ready. API et kubeconfig secrets non transmis. Si échec, arrêter et fournir erreur/état ; aucun retry aveugle ni delete/prune. Suppression ciblée du seul cluster cloudshop-k8s possible après inspection/accord (k3d cluster delete cloudshop-k8s), pas de restauration testée. K3D-01 PREPARED, aucun résultat. Suite : vérifier état et métriques puis import CloudShop, déploiement et accès contrôlé.

## K3D-01a — création observée (24/11/2026)
[OBSERVED] k3d annonce Cluster 'cloudshop-k8s' created successfully, real 1m9.589s, user 0.153s, sys 0.065s ; cluster list 1/1 server, 2/2 agents, loadbalancer true. kubectl avec kubeconfig dédié répond : server-0 Ready control-plane, agents 0 et 1 Ready, v1.35.5+k3s1, OS K3s, kernel 6.1.0-52-amd64, containerd 2.2.3-k3s1. Ages 10–16 s. Nœuds logiques conteneurisés sur une seule VM. Les cinq pods système visibles (CoreDNS, local-path-provisioner, metrics-server et deux jobs helm-install-traefik) sont tous 0/1 ContainerCreating ; aucun statut de disponibilité des services système établi. Mémoire hôte 7.8 GiB total, 1.2 GiB used, 6.5 GiB available, swap 0 ; racine 97G/3.6G used/89G avail (4%). Comparer baseline 622 MiB used, 7.1 GiB available, 3.1G disque used ; différence approximative seulement (arrondis, activité de démarrage et cache). [STATUS] K3D-01a EXECUTED_PASS pour création, accès API et trois nodes Ready uniquement. K3D-01 global en cours : stabilisation système et empreinte au repos non démontrées ; pas de pic, ni mesure de reset, ni preuve post-création des quatre conteneurs historiques. Ne pas recréer le cluster.

## K3D-01b — disponibilité système et empreinte (NEXT)
[PREPARED] Lecture seule avec kubeconfig dédié, vérifier deployments disponibles, jobs d'installation terminés, pods système et métriques, état des conteneurs hôte et ressources. Un Job Completed est normal ; ne pas exiger Ready pour ses pods terminés. Si top nodes échoue, transmettre l'erreur, ne pas installer un autre metrics-server. Les métriques par node logique ne sont pas des mesures de capacité physique indépendantes ; ne pas les additionner pour dimensionner la VM. 
```bash
kubectl --kubeconfig "$HOME/.cloudshop-kubeconfig" get deployments,daemonsets,jobs,pods -n kube-system -o wide
kubectl --kubeconfig "$HOME/.cloudshop-kubeconfig" get nodes
kubectl --kubeconfig "$HOME/.cloudshop-kubeconfig" top nodes
docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}'
free -h
df -h /
```
Attendu : deployments système disponibles, jobs terminés, trois nodes Ready, métriques accessibles ou cause d'indisponibilité identifiée. Si ContainerCreating/Pending persiste, diagnostic ciblé des événements et du pod concerné. Une seule vérification après démarrage ; poursuivre import CloudShop si état sain. Aucun changement ni suppression, pas de charge lourde.
