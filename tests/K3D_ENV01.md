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

## K3D-01b — disponibilité système observée (24/11/2026)
[OBSERVED] Les 3 nodes Ready vers âge 4m36–4m42 ; les 4 deployments kube-system coredns, local-path-provisioner, metrics-server, traefik disponibles 1/1, respectivement images coredns:1.14.3, local-path-provisioner:v0.0.36, metrics-server:v0.8.1, traefik:3.6.13 (images rancher selon sorties). DaemonSet svclb-traefik 3/3, klipper-lb:v0.4.17 ; jobs Helm Traefik et CRD Complete 1/1, durées 79s et 28s ; leurs pods Completed 0/1 normal, tous les autres pods Running/Ready, zéro restart observé. kubectl top nodes répond : agent-0 13m/191Mi, agent-1 11m/188Mi, server-0 46m/725Mi. Docker stats instantanés : serverlb 0.00%/6.238MiB, agent-1 0.95%/188.6MiB, agent-0 1.37%/190.8MiB, server-0 3.78%/725.4MiB ; limites affichées identiques 7.755GiB (hôte partagé, non allocations indépendantes). Quatre conteneurs historiques Up, mêmes publications, mémoire Catalogue 16.31, Commandes 14.06, monolithe 15.16, registry 21.39 MiB. serverlb API 127.0.0.1:16443->6443. Hôte RAM 7.8Gi total, 1.6Gi used, 6.1Gi available, swap 0 ; disque 97G total, 4.9G used, 88G avail, 6%. K3D-01b EXECUTED_PASS, K3D-01 création et disponibilité système constatées. État faiblement chargé à un instant, pas pic ni reset/recréation ni test de charge. Différence arrondie vs baseline ~1GiB RAM utilisée, ~1.8G disque utilisé. P3/P6 restent ouverts. 

## K3D-02a — distribution locale des images (NEXT)
[PREPARED] Choix de conception : démarrer microservices Catalogue/Commandes 1.0, garder monolithe Docker pour comparaison. Importer les deux images déjà validées depuis Docker hôte dans les magasins containerd des trois nœuds k3d, sans exposer le registry loopback ni utiliser des identifiants. Commandes 1.1 importée plus tard au besoin du test d'upgrade. Ne pas confondre import d'image et déploiement, ni test de pull depuis registre par le runtime. Vérifier IDs source exacts avant import ; aucun changement des conteneurs Docker existants. Documentation : https://k3d.io/stable/usage/commands/k3d_image_import/ et https://docs.k3s.io/cli. 
```bash
(
  set -e
  test -z "${DOCKER_HOST:-}"
  test "$(docker context inspect "$(docker context show)" --format '{{.Endpoints.docker.Host}}')" = "unix:///var/run/docker.sock"
  test "$(docker image inspect -f '{{.Id}}' cloudshop-catalogue:1.0)" = "sha256:ae52b6767306d29aef90201619f0dc1cdae6d67a4edf624b27a2b757884fe54e"
  test "$(docker image inspect -f '{{.Id}}' cloudshop-commandes:1.0)" = "sha256:071ef0b65449afbea62e02e30350257970a3815f4503b690a1dceb6393cb1496"

  time k3d image import -c cloudshop-k8s \
    cloudshop-catalogue:1.0 cloudshop-commandes:1.0

  for node in k3d-cloudshop-k8s-server-0 k3d-cloudshop-k8s-agent-0 k3d-cloudshop-k8s-agent-1; do
    echo "=== $node ==="
    docker exec "$node" k3s crictl images | grep -E 'cloudshop-(catalogue|commandes)'
  done
  free -h
  df -h /
)
```
Attendu : les deux références 1.0 visibles sur chacun des trois nœuds, durée de commande et empreinte hôte relevées. Si import ou contrôle échoue, transmettre sorties et ne pas répéter aveuglément ; vérifier chaque ligne image/tag, ne pas supprimer d'images. K3D-02a non exécuté. Ensuite créer namespace dédié et déployer avec imagePullPolicy Never pour vérifier indépendance du registry et DNS Service commandes. Import ne démontre pas accès registry Kubernetes ni readiness applicative.

## K3D-02a — import observé, contrôle incomplet (24/11/2026)
[OBSERVED] IDs Docker hôte conformes : Catalogue sha256:ae52b6767306d29aef90201619f0dc1cdae6d67a4edf624b27a2b757884fe54e, Commandes sha256:071ef0b65449afbea62e02e30350257970a3815f4503b690a1dceb6393cb1496. Le bloc effectivement transmis dans le chat faisait inspect sans assertion d'égalité, contrairement au protocole initial ; égalité confirmée par lecture des sorties. k3d crée tools node, sauvegarde 2 images, importe le tarball vers server-0 et agents 0/1, rapporte suppression du tarball et tools node, puis Successfully imported 2 image(s) into 1 cluster(s). real 58.143s, user .039s, sys .038s. Import déclaré réussi par k3d ; vérification indépendante interrompue sur server-0 avec « No help topic for 'crictl' ». Les autres nœuds et free/df n'ont pas fourni de sorties (set -e). Cause précise de l'indisponibilité crictl non établie. K3D-02a import réussi selon outil, contrôle global REVALIDATION_REQUIRED. Aucun réimport, aucun déploiement. 

## K3D-02a-check — vérification corrigée (NEXT)
[PREPARED] Lecture seule, remplacer le contrôle crictl par k3s ctr -n k8s.io images list (documentation officielle https://docs.k3s.io/add-ons/import-images et https://docs.k3s.io/cli). La boucle sans set -e permet de relever les trois nœuds et ressources même en cas d'erreur ; inspecter chaque sortie, ne pas déduire un succès du seul retour au prompt. Ne pas installer crictl ni réimporter. 
```bash
for node in k3d-cloudshop-k8s-server-0 \
  k3d-cloudshop-k8s-agent-0 \
  k3d-cloudshop-k8s-agent-1; do
  echo "=== $node ==="
  docker exec "$node" k3s ctr -n k8s.io images list \
    | grep -E 'cloudshop-(catalogue|commandes)'
done

free -h
df -h /
```
Attendu : références 1.0 Catalogue et Commandes pour chacun des trois nodes, puis RAM/disque. Si ctr échoue, transmettre erreur exacte ; diagnostic ciblé, pas de modification. Les digests manifestes ctr ne sont pas nécessairement les IDs locaux Docker. Suite : déploiement seulement après preuve.

## K3D-02a-check — seconde inspection échouée (24/11/2026)
[OBSERVED] Les trois nœuds server-0, agent-0 et agent-1 répondent « No help topic for 'ctr' » à k3s ctr. Les deux variantes de sous-commande proposées sont incompatibles avec le binaire présent dans les nœuds ; cause exacte non démontrée. Pas de réimport ni mutation. free : 7.8Gi total, 1.6Gi used, 2.4Gi free, 4.0Gi buff/cache, 6.1Gi available, swap 0. df : 97G total, 5.4G used, 87G avail, 6%. Différence arrondie ~0.5G used depuis K3D-01b ; pas attribution exacte au seul import. Import rapporté réussi (58.143s), présence indépendante toujours non prouvée. 

## K3D-02a-api — contrôle via Kubernetes (NEXT)
[PREPARED] Remplacer les sous-commandes internes non fonctionnelles par lecture de Node.status.images (liste d'images rapportée par kubelet), sans modifier ni installer quoi que ce soit. Références : https://kubernetes.io/docs/reference/kubernetes-api/cluster-resources/node-v1/ et https://pkg.go.dev/k8s.io/kubernetes/pkg/kubelet/nodestatus. 
```bash
kubectl --kubeconfig "$HOME/.cloudshop-kubeconfig" get nodes \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\n"}{range .status.images[*]}{.names}{"\n"}{end}{end}' \
  | grep -E '^(k3d-cloudshop-k8s-)|cloudshop-(catalogue|commandes)'
```
Attendu : noms des 3 nœuds et références Catalogue/Commandes 1.0 rapportées sous chacun. Une absence dans la liste n'est pas une preuve d'absence du cache (limites de nombre de noms/images et délai de mise à jour). Si contrôle incomplet, ne pas prolonger les vérifications auxiliaires : proposer une vérification fonctionnelle par pods ciblés avec imagePullPolicy Never sur les nœuds concernés, sans réimport automatique. Ne déclarer PASS qu'avec preuves ; déploiement applicatif après examen. Aucun état de classe validé.

## K3D-02a-api — présence des images confirmée (24/11/2026)
[OBSERVED] Node.status.images retourne docker.io/library/cloudshop-catalogue:1.0 et docker.io/library/cloudshop-commandes:1.0 pour agent-0, agent-1 et server-0. Six références observées, import 58.143s déjà constaté. K3D-02a EXECUTED_PASS pour import et présence déclarée par kubelet sur les trois nœuds ; les échecs crictl/ctr restent historisés, cause exacte inconnue. Pas de preuve d'exécution ni d'égalité des digests distants par cette lecture. Aucun réimport nécessaire.

## K3D-02b — premier déploiement (NEXT)
[PREPARED] Deux Deployments 1 replica chacun, Service interne ClusterIP commandes:8080, namespace neuf cloudshop. Artefact [cloudshop-initial.yaml](../labs/day-01/kubernetes/cloudshop-initial.yaml) préparé à partir des routes et valeurs réelles de CloudShop. Images entièrement qualifiées selon Node.status.images et imagePullPolicy Never ; readinessProbe /health locale (ne teste pas la commande métier). Pas de port hôte, pas de Service Catalogue à cette étape, aucun accès externe. Pas d'affinité imposée ni de limite de ressources arbitraire ; placement réel à observer, distribution multi-node non garantie, requests/limits et charge à étudier ensuite. Choix PREP pour reproductibilité, ne préjuge pas des commandes pédagogiques impératives de J1 ni du TP YAML J2. Créer namespace uniquement si absent (create échoue si existant), kubeconfig isolé et endpoint vérifié avant écriture. Le bloc utilise le contenu exact du manifeste versionné, pas de synchronisation Git requise sur VM.
```bash
(
  set -e
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  kubectl create namespace cloudshop
  time kubectl apply -f - <<'YAML'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: commandes
  namespace: cloudshop
spec:
  replicas: 1
  selector:
    matchLabels:
      app: commandes
  template:
    metadata:
      labels:
        app: commandes
    spec:
      containers:
        - name: commandes
          image: docker.io/library/cloudshop-commandes:1.0
          imagePullPolicy: Never
          ports:
            - containerPort: 8080
          readinessProbe:
            httpGet:
              path: /health
              port: 8080
---
apiVersion: v1
kind: Service
metadata:
  name: commandes
  namespace: cloudshop
spec:
  type: ClusterIP
  selector:
    app: commandes
  ports:
    - port: 8080
      targetPort: 8080
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: catalogue
  namespace: cloudshop
spec:
  replicas: 1
  selector:
    matchLabels:
      app: catalogue
  template:
    metadata:
      labels:
        app: catalogue
    spec:
      containers:
        - name: catalogue
          image: docker.io/library/cloudshop-catalogue:1.0
          imagePullPolicy: Never
          ports:
            - containerPort: 8080
          env:
            - name: ORDERS_URL
              value: http://commandes:8080
          readinessProbe:
            httpGet:
              path: /health
              port: 8080
YAML
  time kubectl -n cloudshop rollout status deployment/commandes --timeout=120s
  time kubectl -n cloudshop rollout status deployment/catalogue --timeout=120s
  kubectl -n cloudshop get deployments,pods,services -o wide
  kubectl -n cloudshop get endpointslices -l kubernetes.io/service-name=commandes
)
```
Attendu : deux Deployments 1/1, deux Pods Running/Ready, EndpointSlice commandes avec endpoint prêt. En cas d'échec, envoyer erreur et sortie obtenue ; ne pas rejouer le bloc complet, ne pas supprimer le namespace. Rollback éventuel : retirer uniquement les objets de ce manifeste après vérification et accord, conserver cluster et Docker existants. Temps apply et rollout distincts, pas de mesure métier. Ensuite tester DNS/HTTP interne et exposition Catalogue contrôlée, puis scale et placement réel. Aucun PASS nouveau avant sorties.

## K3D-02b — déploiement initial observé (24/11/2026)
[OBSERVED] Namespace cloudshop, deployments commandes/catalogue et service commandes créés. Apply real 0.233s ; attentes rollout commandes 5.530s et catalogue 0.067s (déjà prêt lors de la seconde attente, pas durée complète de démarrage). Deux deployments 1/1 Ready/Available, pods Running 1/1, zéro restart. Catalogue catalogue-567c68546d-s6njg sur agent-0, IP pod 10.42.1.5 ; Commandes commandes-f6f9f8774-gpr6b sur agent-1, IP pod 10.42.3.5. Service commandes ClusterIP 10.43.125.173:8080, selector app=commandes, EndpointSlice commandes-5z54k avec endpoint 10.42.3.5:8080. Adresses éphémères de lab, pas de config fixe. K3D-02b EXECUTED_PASS (déploiement et placement observé sur deux nœuds logiques distincts), pas encore de preuve DNS ou métier ni HA. Pas de Service catalogue à cette étape.

## K3D-02c — Services et trafic interne (NEXT)
[PREPARED] Créer uniquement Service ClusterIP catalogue par kubectl expose, équivalent fonctionnel au [manifeste](../labs/day-01/kubernetes/cloudshop-catalogue-service.yaml), puis tester depuis le pod Catalogue via Python stdlib déjà disponible : DNS commandes, health Commandes sur autre node, catalogue produits, POST métier via Service catalogue, logs des deux services. Python est un outil de validation PREP, pas un exercice de programmation. Aucun port publié, aucune installation. Le test n'est pas une preuve de l'accès navigateur ni de load balancing entre replicas. 
```bash
(
  set -e
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  kubectl -n cloudshop expose deployment catalogue \
    --type=ClusterIP --port=8080 --target-port=8080

  kubectl -n cloudshop get svc,endpointslices

  kubectl -n cloudshop exec -i deployment/catalogue -- python - <<'PY'
import socket
import urllib.request
import json

print("DNS commandes:", socket.gethostbyname("commandes"))
for url in (
    "http://commandes:8080/health",
    "http://catalogue:8080/api/products"
):
    with urllib.request.urlopen(url, timeout=5) as r:
        print(url, "HTTP", r.status, r.read().decode())

request = urllib.request.Request(
    "http://catalogue:8080/api/orders",
    data=b'{"product_id":"P01","quantity":2}',
    headers={"Content-Type":"application/json"},
    method="POST"
)
with urllib.request.urlopen(request, timeout=5) as r:
    result = json.load(r)
    print("ORDER HTTP", r.status, json.dumps(result, ensure_ascii=False))
    assert r.status == 200 and result["total_cents"] == 5000
    assert result["order_version"] == "1.0"
PY

  kubectl -n cloudshop logs deployment/catalogue --tail=5
  kubectl -n cloudshop logs deployment/commandes --tail=5
)
```
Attendu : deux Services et endpoints, DNS commandes résout ClusterIP, HTTP 200 health/produits/commande, 3 produits, total_cents=5000, version 1.0, instance Commandes correspondant au pod courant, logs POST sur les deux. Si erreur, ne pas rejouer expose (service possiblement créé) ; transmettre sortie, diagnostiquer l'étape précise. Suite : port-forward catalogue loopback 18083 et accès client, scale et récupération pod. Aucune suppression ni mesure de pic à cette étape.

## K3D-02c — trafic interne et commande observés (24/11/2026)
[OBSERVED] Service catalogue exposé en ClusterIP 10.43.169.176:8080, EndpointSlice catalogue-j8nr8 -> 10.42.1.5. Service commandes inchangé 10.43.125.173:8080, EndpointSlice commandes-5z54k -> 10.42.3.5. DNS commandes résout exactement 10.43.125.173. GET commandes /health HTTP 200, GET catalogue /api/products HTTP 200 (P01 Clavier 2500, P02 Souris 1500, P03 Casque 4000 centimes), POST catalogue /api/orders HTTP 200, P01 quantité 2 total_cents 5000, order_version 1.0, order_instance commandes-f6f9f8774-gpr6b, message Commande simulée acceptée. Logs Catalogue instance catalogue-567c68546d-s6njg GET /api/products 200 0.12ms et POST /api/orders 200 38.02ms ; Commandes POST /internal/orders 200 0.23ms ; probes santé 200. Durées applicatives ponctuelles, pas benchmark ni mesure isolée de latence réseau. K3D-02c EXECUTED_PASS : DNS, service et trafic métier inter-nœuds logiques. Aucun accès navigateur/port-forward ni scaling encore observés. 

## K3D-03 — accès contrôlé depuis Windows (NEXT)
[PREPARED] Pas de NodePort ni exposition publique. Garder Service catalogue ClusterIP. Sur terminal SSH ENV-01, vérifier port local 18083 et démarrer au premier plan :
```bash
ss -lntH 'sport = :18083'
kubectl --kubeconfig "$HOME/.cloudshop-kubeconfig" -n cloudshop port-forward --address 127.0.0.1 service/catalogue 18083:8080
```
Si port occupé, ne pas lancer port-forward et signaler. Attendu Forwarding from 127.0.0.1:18083 -> 8080. Garder terminal ouvert. Sur Windows PowerShell distinct, utiliser le même hôte SSH ENV-01 et le port 2282 déjà observé dans CS-01b, remplacer le placeholder par l'adresse réellement utilisée (ne pas publier IP privée dans Git) :
```powershell
ssh -p 2282 -N -o ExitOnForwardFailure=yes -L 127.0.0.1:28083:127.0.0.1:18083 ben@HOTE_SSH_ENV01
```
Laisser ouvert ; sur autre PowerShell :
```powershell
curl.exe -sS -i http://127.0.0.1:28083/health
```
Puis saisir manuellement http://127.0.0.1:28083/ dans navigateur et commander Clavier x2. Attendu HTTP 200 et 50 EUR, deux instances Pod distinctes, version 1.0. Communiquer sortie et capture recadrée sans informations privées. Le port-forward vers Service sélectionne un Pod, ne démontre pas la répartition entre replicas. Ce chemin d'accès est temporaire ; Ctrl+C dans les deux terminaux dédiés pour arrêter les tunnels seulement, pas les workloads. Ne pas changer firewall/VPN/HAProxy. Si erreur, transmettre celle-ci sans rejouer création de Service. Après preuve, scale et auto-réparation, mesurer ressources. Aucun PASS anticipé.

## K3D-03a — accès navigateur échoué, diagnostic (26/11/2026)
[OBSERVED] Utilisateur rapporte « 127.0.0.1 n'autorise pas la connexion », ERR_CONNECTION_REFUSED. Aucun résultat de lancement port-forward ou SSH ni test curl transmis. K3D-03 tentative navigateur EXECUTED_FAIL, cause inconnue ; ne pas déduire panne Kubernetes ou pare-feu. Dernière preuve applicative interne PASS le 24/11 ; état actuel à vérifier. Connexions temporaires éventuellement fermées, hypothèse uniquement.
[PREPARED] Dans une autre session SSH sur ENV-01 (laisser port-forward éventuel ouvert) :
```bash
ss -lntp 'sport = :18083'
curl -sS -i --max-time 5 http://127.0.0.1:18083/health
``
Dans PowerShell Windows, hors session SSH :
```powershell
Test-NetConnection -ComputerName 127.0.0.1 -Port 28083
``
Transmettre les trois sorties. Si listener VM absent, rétablir port-forward après vérification état du service/pods ; si VM HTTP 200 et Windows TcpTestSucceeded False, rétablir tunnel SSH avec hôte réel et port 2282. Si listener VM présent mais HTTP échoue, examiner terminal port-forward. Si Windows True, tester curl.exe puis navigateur. Aucune mutation de l'infrastructure, aucun changement VPN/firewall, aucune suppression. Ne pas lancer de deuxième tunnel sans vérifier collisions. K3D-03 reste ouvert.

## K3D-03a — diagnostic observé (26/11/2026)
[OBSERVED] Windows Test-NetConnection 127.0.0.1:28083 : PingSucceeded True, TcpTestSucceeded False. ENV-01 ss : LISTEN 127.0.0.1:18083 kubectl PID317330 fd8 ; curl /health HTTP/1.0 200 OK, CloudShop Python/3.12.16, Date 26 Nov 2026 08:43:22 GMT, JSON {"status":"ok","component":"catalogue"}. Port-forward fonctionnel à cet instant. Le problème est l'accès au port local Windows, tunnel absent/non fonctionnel ; cause exacte non prouvée. Aucun changement cluster.

## K3D-03b — rétablir le tunnel Windows (NEXT)
[PREPARED] Ne pas relancer port-forward. Dans PowerShell Windows hors SSH, remplacer HOTE_SSH_ENV01 par l'hôte réellement utilisé (port 2282 déjà validé historiquement) :
```powershell
ssh -p 2282 -N -o ExitOnForwardFailure=yes -L 127.0.0.1:28083:127.0.0.1:18083 ben@HOTE_SSH_ENV01
```
Laisser cette fenêtre ouverte ; absence de prompt après authentification normale avec -N. Dans une autre fenêtre PowerShell :
```powershell
curl.exe -sS -i --max-time 5 http://127.0.0.1:28083/health
```
Si HTTP200, saisir http://127.0.0.1:28083/ dans navigateur et commander Clavier x2 ; preuve UI attendue. Si SSH échoue, communiquer erreur expurgée ; pas de modification VPN/firewall ni nouveau tunnel concurrent. K3D-03 global ouvert.

## K3D-03b — accès navigateur confirmé (26/11/2026)
[OBSERVED] Capture Windows à 127.0.0.1:28083 : CloudShop, 3 produits, Clavier 25 EUR sélectionné x2, « Commande simulée acceptée — 50,00 € », architecture microservices, Catalogue 1.0 catalogue-567c68546d-s6njg, dernière réponse Commandes 1.0 commandes-f6f9f8774-gpr6b. Même instances que K3D-02b. K3D-03 EXECUTED_PASS sur accès UI et transaction après échec initial ; pas de nouvelle sortie SSH/curl Windows, cause exacte de l'échec initial inconnue. Capture décrite, binaire non archivé (barre favoris privée à exclure de tout support). Aucun changement cluster observé. Port-forward Catalogue ne démontre pas la répartition de charge.

## K3D-04a — scale et répartition du Service Commandes (NEXT)
[PREPARED] Scale manuel de 1 à 3 replicas Commandes uniquement, laisser Catalogue à 1 pour conserver le port-forward et identifier clairement le composant qui évolue. Aucun changement d'image ni code, aucun arrêt des conteneurs Docker. Utiliser garde --current-replicas=1 et kubeconfig dédié. Observer placement réel, endpoints et 30 commandes synthétiques séquentielles (pas test de charge ni garantie d'équilibrage égal). La requête part de localhost dans le pod Catalogue, lequel appelle commandes:8080 via Service ; évite de confondre port-forward vers un Pod et répartition du Service. Python stdlib déjà présent, validation PREP. 
```bash
(
  set -e
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  kubectl -n cloudshop scale deployment/commandes \
    --current-replicas=1 --replicas=3

  time kubectl -n cloudshop rollout status deployment/commandes --timeout=120s
  kubectl -n cloudshop get deployments,pods -o wide
  kubectl -n cloudshop get endpointslices -l kubernetes.io/service-name=commandes -o wide

  kubectl -n cloudshop exec -i deployment/catalogue -- python - <<'PY'
import urllib.request
import json
from collections import Counter

instances = Counter()
for i in range(30):
    req = urllib.request.Request(
        "http://127.0.0.1:8080/api/orders",
        data=b'{"product_id":"P01","quantity":2}',
        headers={"Content-Type":"application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=5) as response:
        result = json.load(response)
        assert response.status == 200
        assert result["total_cents"] == 5000
        assert result["order_version"] == "1.0"
        instances[result["order_instance"]] += 1

print("30 commandes HTTP 200, total 5000 centimes chacune")
for instance, count in sorted(instances.items()):
    print(instance, count)
PY

  kubectl -n cloudshop top pods
  free -h
  df -h /
)
```
Attendu : Commandes 3/3, Catalogue 1/1, trois endpoints, 30 HTTP200 total 5000/version1.0, noms et comptes des instances effectivement sollicitées. Observer distribution sans exiger exactement 10/10/10 ; placement sur chaque node non garanti. Si une instance non observée, ne pas affirmer distribution complète ; analyser sans répéter scale. top pods est instantané, peut être temporairement indisponible pour nouveaux pods. Si erreur envoyer sorties, ne pas rejouer le bloc intégral ni supprimer de ressources. Retour ciblé à 1 replica possible après accord. Aucun PASS avant preuve ; prochaine étape self-healing d'un Pod Commandes, distinct de panne de node, puis mesures et priorités J2/J3.

## K3D-04a — scale observé, répartition non démontrée (26/11/2026)
[OBSERVED] Scale commandes 1→3, rollout status real 3.162s. Catalogue 1/1 inchangé, commandes 3/3, pods Running 1/1, zéro restart. Catalogue catalogue-567c68546d-s6njg agent-0 (10.42.1.5) ; commandes-f6f9f8774-2bpmq server-0 (10.42.0.5), -4jff9 agent-0 (10.42.1.6), -gpr6b agent-1 (10.42.3.5). Nouveaux pods âgés 3s, anciens 35h. EndpointSlice commandes-5z54k liste trois IP. 30 commandes HTTP200, total 5000 centimes et v1.0 assertés ; gpr6b=30, 2bpmq=0, 4jff9=0. K3D-04a PASS scale, placement trois nodes logiques et disponibilité fonctionnelle ; critère répartition REVALIDATION_REQUIRED, pas de preuve de panne ou de défaut réseau. top pods seulement Catalogue 1m/20Mi et Commandes gpr6b 1m/13Mi ; absence de métriques nouveaux pods, pas consommation totale. Hôte 7.8Gi total/1.8Gi used/6.0Gi avail, swap 0, disque 5.4G used/87G libre. Mesure instantanée, pas de charge soutenue.

## K3D-04b — contrôle ciblé après convergence (NEXT)
[PREPARED] Hypothèse possible : requêtes immédiatement après rollout, délai de propagation des EndpointSlices aux règles réseau ; mode proxy et cause non établis. Docs version 1.35 : https://v1-35.docs.kubernetes.io/docs/reference/networking/virtual-ips/ . Le Service ne garantit ni round-robin HTTP ni égalité des comptes ; sessionAffinity et internalTrafficPolicy à observer. Code Catalogue inspecté : urlopen sur ORDERS_URL à chaque commande, aucune connexion persistante explicitement configurée. Refaire seulement le test métier, pas scale, 30 requêtes espacées 0.3s, et relever endpoints Ready et métriques. Aucune modification de config ni suppression. 
```bash
(
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  kubectl -n cloudshop get svc commandes \
    -o jsonpath='affinity={.spec.sessionAffinity}{"\n"}internalTrafficPolicy={.spec.internalTrafficPolicy}{"\n"}'
  kubectl -n cloudshop get endpointslices \
    -l kubernetes.io/service-name=commandes \
    -o jsonpath='{range .items[*].endpoints[*]}{.targetRef.name}{" ready="}{.conditions.ready}{"\n"}{end}'

  kubectl -n cloudshop exec -i deployment/catalogue -- python - <<'PY'
import urllib.request
import json
import time
from collections import Counter

instances = Counter()
for i in range(30):
    req = urllib.request.Request(
        "http://127.0.0.1:8080/api/orders",
        data=b'{"product_id":"P01","quantity":2}',
        headers={"Content-Type":"application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=5) as r:
        result = json.load(r)
        assert r.status == 200 and result["total_cents"] == 5000
        assert result["order_version"] == "1.0"
        instances[result["order_instance"]] += 1
    time.sleep(0.3)

print("30 commandes HTTP 200")
for instance, count in sorted(instances.items()):
    print(instance, count)
PY

  kubectl -n cloudshop top pods
)
```
Attendu : affinity None, internalTrafficPolicy Cluster, 3 endpoints prêts ; observer réponses 200 et noms d'instances. Si plusieurs répondent, distribution observée, aucun nombre égal imposé ; 3/3 souhaité pour démo. Si toujours une seule, cause à diagnostiquer de manière ciblée (requêtes directes à Service /info depuis Catalogue, comparaison endpoints, vérification proxy), ne pas déclarer PASS distribution. La boucle extérieure sans set -e conserve sortie top même si test échoue ; vérifier erreurs. Ensuite auto-réparation Pod. Pas de test de charge ou de HA physique.

## K3D-04b — répartition confirmée (26/11/2026)
[OBSERVED] Service commandes affinity=None, internalTrafficPolicy=Cluster ; endpoints gpr6b, 4jff9, 2bpmq ready=true. 30 requêtes espacées, toutes HTTP200 et assertions total 5000/v1.0 satisfaites. Distribution 2bpmq=9 (30%), 4jff9=12 (40%), gpr6b=9 (30%). K3D-04b EXECUTED_PASS pour répartition observée entre 3 instances ; premier résultat 30/0/0 conservé, cause précise non démontrée, convergence possible. Pas de garantie d'équilibrage égal ni de benchmark. top pods : Catalogue 1m/20Mi, trois Commandes chacun 1m/13Mi ; somme descriptive 4m/59Mi, instantané, pas pic ni mesure hôte. K3D-04 scale/distribution validés dans ce périmètre.

## K3D-05 — auto-réparation d'un Pod (NEXT)
[PREPARED] Démontrer réconciliation ReplicaSet après suppression volontaire d'un seul Pod Commandes existant (gpr6b). Contrôles du cluster, 3/3 replicas et propriétaire/label avant mutation. Ne pas toucher aux autres Pods, Deployment, Service, nœuds, Docker ou production. Catalogue reste actif ; pas de modification du port-forward. Suppression normale sans force, pas de changement de replicas. Le chronométrage englobe la suppression et l'attente rollout ; ne mesure ni durée d'interruption du client ni pic de ressources. Le service peut transitoirement échouer ; pas de garantie zéro interruption. 
```bash
(
  set -e
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  victim=commandes-f6f9f8774-gpr6b

  test "$(kubectl -n cloudshop get deployment commandes -o jsonpath='{.spec.replicas}/{.status.availableReplicas}')" = "3/3"
  test "$(kubectl -n cloudshop get pod "$victim" -o jsonpath='{.metadata.labels.app}/{.metadata.ownerReferences[0].name}')" = "commandes/commandes-f6f9f8774"

  kubectl -n cloudshop get pods -l app=commandes -o wide

  time (
    kubectl -n cloudshop delete pod "$victim" --timeout=90s
    kubectl -n cloudshop rollout status deployment/commandes --timeout=120s
  )

  kubectl -n cloudshop get deployments,pods -o wide
  kubectl -n cloudshop get endpointslices \
    -l kubernetes.io/service-name=commandes \
    -o jsonpath='{range .items[*].endpoints[*]}{.targetRef.name}{" ready="}{.conditions.ready}{"\n"}{end}'

  kubectl -n cloudshop exec -i deployment/catalogue -- python - <<'PY'
import urllib.request
import json

req = urllib.request.Request(
    "http://127.0.0.1:8080/api/orders",
    data=b'{"product_id":"P01","quantity":2}',
    headers={"Content-Type":"application/json"},
    method="POST"
)
with urllib.request.urlopen(req, timeout=5) as r:
    result = json.load(r)
    print("HTTP", r.status, result)
    assert r.status == 200 and result["total_cents"] == 5000
    assert result["order_version"] == "1.0"
PY
)
```
Attendu : gpr6b disparu, nouveau nom Pod, deux autres Pods conservés, Deployment 3/3, trois endpoints Ready après convergence, commande HTTP200 5000 centimes v1.0. Comparer avant/après ; ne pas présumer le placement du remplaçant. Si garde échoue, ne pas poursuivre ni choisir un autre Pod sans constater l'état. Si suppression/rollout échoue, envoyer sorties, pas de répétition aveugle. La commande métier après récupération ne prouve pas la continuité pendant la suppression. Ce test illustre disparition d'un Pod, pas panne de node, redémarrage conteneur, liveness ou HA physique. Suite : prioriser essais GitOps, stockage/DB et observabilité avec mesures et capacité avant 30/11 ; aucun dimensionnement final.

## K3D-05 — auto-réparation constatée (26/11/2026)
[OBSERVED] Pod commandes-f6f9f8774-gpr6b supprimé normalement. Commande delete + rollout real 32.092s (user 0.116s sys 0.011s). Nouveau pod commandes-f6f9f8774-7cmsq Ready 1/1 sur agent-1 IP 10.42.3.6, âge 32s ; 2bpmq et 4jff9 inchangés, Catalogue catalogue-567c68546d-s6njg inchangé. Commandes 3/3 Ready/available, Catalogue 1/1, zéro restart des pods affichés. EndpointSlice 4jff9, 2bpmq et 7cmsq ready=true. POST métier HTTP200 P01 x2 total5000, v1.0, instance 2bpmq. K3D-05 EXECUTED_PASS pour remplacement Pod et fonctionnement après récupération. Aucun contrôle de disponibilité durant suppression, aucun temps d'interruption mesuré, pas de panne de node/HA physique. Pas de nouveau test J1 immédiat ; prioriser [essais avancés](ADVANCED_CAPACITY_ENV01.md). P3 et gates de répétition/classe restent ouverts.
