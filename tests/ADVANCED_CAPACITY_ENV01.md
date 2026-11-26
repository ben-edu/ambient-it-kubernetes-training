# Essais avancés et capacité — ENV-01
[PREPARED 26/11/2026] K3D-05 terminé ; garder cloudshop (Catalogue 1, Commandes 3) et cluster existant. [Stratégie](TEST_STRATEGY.md), [J2](../labs/day-02/PLAN.md), [J3](../labs/day-03/PLAN.md), [sizing](../docs/architecture/RESOURCE_SIZING.md). Préférence infrastructure corrigée le 25/11 : pool Proxmox délégué si disponible, sinon cinq VM ; quota proposé non benchmarké, aucune confirmation fournisseur. [Rectificatif](../docs/architecture/PROXMOX_DELEGATED_POOL_2026-11-25.md).

## ADV-00 — préconditions ciblées avant charges avancées (NEXT)
Lecture seule sur ENV-01, vérifier StorageClass/PVC, namespaces, métriques et Helm éventuel ; actualiser mesure hôte avant essai. Ne pas utiliser ENV-02 non auditée ni prod. Demander confirmation du point de retour actuel (backup antérieur déclaré, restauration non testée ; snapshot avant essais lourds si disponible, ne pas créer sans périmètre confirmé). Les capacités allocatable des nœuds logiques se rapportent au même hôte, pas une somme de ressources indépendantes. 
```bash
(
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  kubectl get storageclass
  kubectl get pvc -A
  kubectl get namespaces
  kubectl get nodes -o custom-columns='NAME:.metadata.name,CPU:.status.allocatable.cpu,MEMORY:.status.allocatable.memory'
  kubectl top nodes
  command -v helm && helm version --short
  free -h
  df -h /
  vmstat 1 3
)
```
Si Helm absent, noter seulement, pas d'installation automatique. Si API/metrics ou ressources problématiques, diagnostic ciblé. Aucune mutation. 
## Ordre proposé des essais nouveaux
1. Stockage dynamique et base répliquée (PVC, StatefulSet, réplication réellement observée), mesurer avant/pendant/après ; ne pas assimiler local-path à stockage distribué. 
2. GitOps Argo CD isolé, flux Git→sync et version applicative ; ne pas présumer la cible d'ENV-02.
3. Journalisation et observabilité : Fluentd, Prometheus, Grafana, OpenTelemetry Operator + trace réelle, versions et dépendances vérifiées avant installation. Éviter deux piles de logs redondantes. 
4. Mesures cumulées et par phase, pics échantillonnés, coût images/stockage, reset. Installer progressivement, contrôler pression hôte, capacité et rollback ; ne pas cumuler charges lourdes sur 2 vCPU/7.8Gi sans contrôle. Protocole de mesure et manifests spécifiques à préparer après ADV-00, pas de PASS anticipé. Pas de sizing final ni preuve 4 stagiaires simultanés.

## ADV-00 — état observé (26/11/2026)
[OBSERVED] StorageClass local-path (default), rancher.io/local-path, reclaim Delete, WaitForFirstConsumer, expansion false, aucun PVC. Namespaces cloudshop, default, kube-node-lease, kube-public, kube-system. Allocatable 2 CPU / 8131752Ki sur chacun des trois nodes logiques : même hôte, ne pas sommer. top nodes agent-0 15m/301Mi, agent-1 11m/253Mi, server-0 48m/724Mi. Aucun résultat de command -v helm/version, Helm non détecté dans PATH (pas preuve d'absence ailleurs). RAM hôte 7.8Gi total/1.7Gi used/6.0Gi avail, swap 0 ; disque 97G/5.4G used/87G avail ; vmstat idle 97/96/97%, wa 1/0/0, si/so 0. Premier échantillon vmstat moyenne depuis boot, suivants intervalles ; aucun pic. ADV-00 lecture seule EXECUTED_PASS, disponibilité du point de retour actuel non confirmée, backup antérieur déclaré non testé. Pas de charge lourde maintenant.

## ADV-01 — persistance et identité StatefulSet (NEXT)
[PREPARED] Test léger sans installation ni téléchargement : image Catalogue 1.0 importée précédemment sur les trois nodes, utilisée uniquement comme runtime Python avec serveur HTTP statique de test, pas comme nouvelle instance CloudShop. Namespace neuf cloudshop-storage, StatefulSet stockage à 1 replica et Service headless, PVC 1Gi local-path et emptyDir. Fichier [storage-probe.yaml](../labs/day-03/kubernetes/storage-probe.yaml). Non-root UID/GID10001, fsGroup10001 ; si permissions volume échouent, diagnostiquer, pas de chmod global. Requests/limits fixées comme garde-fou pour ce petit test, pas mesures. La suppression d'un seul Pod de test est prévue, jamais du PVC ni du namespace ; créer échoue si namespace existe. Le PVC est lié au stockage local/node, pas réplication de données ni preuve de capacité 1Gi effectivement réservée. Ne pas installer de base lourde avant point de retour confirmé. 
```bash
(
  set -e
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  kubectl create namespace cloudshop-storage
  kubectl apply -f - <<'YAML'
apiVersion: v1
kind: Service
metadata:
  name: stockage
  namespace: cloudshop-storage
spec:
  clusterIP: None
  selector:
    app: stockage
  ports:
    - port: 8080
      targetPort: 8080
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: stockage
  namespace: cloudshop-storage
spec:
  serviceName: stockage
  replicas: 1
  selector:
    matchLabels:
      app: stockage
  template:
    metadata:
      labels:
        app: stockage
    spec:
      terminationGracePeriodSeconds: 5
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
        runAsGroup: 10001
        fsGroup: 10001
      containers:
        - name: test
          image: docker.io/library/cloudshop-catalogue:1.0
          imagePullPolicy: Never
          command: ["python", "-m", "http.server", "8080", "--directory", "/data"]
          ports:
            - containerPort: 8080
          readinessProbe:
            httpGet:
              path: /
              port: 8080
          resources:
            requests:
              cpu: 10m
              memory: 32Mi
            limits:
              cpu: 200m
              memory: 96Mi
          volumeMounts:
            - name: data
              mountPath: /data
            - name: temporaire
              mountPath: /temporaire
      volumes:
        - name: temporaire
          emptyDir: {}
  volumeClaimTemplates:
    - metadata:
        name: data
      spec:
        accessModes: ["ReadWriteOnce"]
        storageClassName: local-path
        resources:
          requests:
            storage: 1Gi
YAML

  time kubectl -n cloudshop-storage rollout status statefulset/stockage --timeout=180s
  kubectl -n cloudshop-storage get pods,pvc -o wide

  old_uid=$(kubectl -n cloudshop-storage get pod stockage-0 -o jsonpath='{.metadata.uid}')
  pv=$(kubectl -n cloudshop-storage get pvc data-stockage-0 -o jsonpath='{.spec.volumeName}')
  test -n "$old_uid" && test -n "$pv"
  kubectl get pv "$pv" -o wide

  kubectl -n cloudshop-storage exec stockage-0 -- python -c 'from pathlib import Path; Path("/data/marker.txt").write_text("CLOUDSHOP-PERSISTANT"); Path("/temporaire/marker.txt").write_text("CLOUDSHOP-TEMPORAIRE"); print("Deux fichiers ecrits")'

  time (
    kubectl -n cloudshop-storage delete pod stockage-0 --timeout=90s
    kubectl -n cloudshop-storage wait --for=create pod/stockage-0 --timeout=120s
    kubectl -n cloudshop-storage wait --for=condition=Ready pod/stockage-0 --timeout=120s
  )

  new_uid=$(kubectl -n cloudshop-storage get pod stockage-0 -o jsonpath='{.metadata.uid}')
  test "$old_uid" != "$new_uid"
  test "$(kubectl -n cloudshop-storage get pvc data-stockage-0 -o jsonpath='{.spec.volumeName}')" = "$pv"
  printf 'Old UID: %s\nNew UID: %s\nSame PV: %s\n' "$old_uid" "$new_uid" "$pv"

  kubectl -n cloudshop-storage exec stockage-0 -- python -c 'from pathlib import Path; p=Path("/data/marker.txt"); t=Path("/temporaire/marker.txt"); print("PVC:", p.read_text()); print("emptyDir existe:", t.exists()); assert p.read_text()=="CLOUDSHOP-PERSISTANT" and not t.exists()'
  kubectl -n cloudshop-storage get pods,pvc -o wide
  free -h
  df -h /
)
```
Attendu : PVC Bound, stockage-0 Ready ; deux marqueurs écrits, suppression/recréation Pod avec même nom mais UID différent, même PV, marqueur PVC présent et emptyDir absent. Vérifier résultats et temps ; ne pas assimiler temps suppression+attente à indisponibilité. Si erreur, transmettre sorties, ne pas rejouer création/suppression aveuglément. Garder StatefulSet/PVC pour démo, pas de cleanup automatique ; reclaim Delete implique risque de perte lors de suppression du PVC. Ce test couvre T03-A/B en partie (persistance et identité), pas T03-C réplication DB. Suite après preuve : base réellement répliquée et mesures, vérifier snapshot/rollback avant charge avancée.

## ADV-01 — persistance et identité observées (26/11/2026)
[OBSERVED] Namespace cloudshop-storage, Service headless stockage, StatefulSet stockage créés. Attente rollout 17.682s. Pod stockage-0 Ready 1/1, zéro restart, agent-1 IP10.42.3.8 ; PVC data-stockage-0 Bound PV pvc-4b826e46-431a-45fe-bba1-3b7a3d376578, 1Gi RWO local-path reclaim Delete. Deux fichiers écrits. Suppression/recréation normale + attentes 12.029s ; UID 9a350465-36ec-4b52-a765-00b344710870 → 92532797-f63b-4919-bcb3-446ae3ef5950, même nom/PV et node agent-1, IP10.42.3.9, 1/1 Ready zéro restart. PVC: CLOUDSHOP-PERSISTANT ; emptyDir existe: False. Assertions franchies. Hôte 7.8Gi total/1.8Gi used/6.0Gi avail, swap 0, disque 5.4G used/87G avail. ADV-01 EXECUTED_PASS pour provisionnement, persistance après remplacement sur même node et identité StatefulSet, pas de réplication ni mobilité PV, pas de preuve de capacité réellement réservée. Préserver ressources, aucun cleanup. Temps de commandes, pas temps de coupure.

## ADV-02a — décision de sécurité et choix DB (NEXT)
[PROPOSAL] PostgreSQL Primary + Standby, réplication physique WAL, deux nodes logiques distincts avec PVC local-path distincts ; écrire une donnée sur Primary et la relire sur Standby, vérifier pg_is_in_recovery/pg_stat_replication et état streaming. Pas de prétention à failover automatique, HA physique, stockage distribué ni connexion CloudShop à une base réelle. Choisir image/version et méthode reproductible après vérification de sources officielles, aucun secret réel ; namespace isolé et ressources bornées, mesures hôte avant/pendant/après. Helm non détecté ; ne pas installer une pile arbitraire. [OPEN] Snapshot/backup actuel ENV-01 avant installation DB et charges avancées non confirmé ; demander confirmation au formateur, ne pas lancer installation tant que point de retour non établi. Backup antérieur déclaré, restauration non testée. Une fois confirmé, préparer manifeste et protocole exacts. Aucun résultat ADV-02.

## ADV-02a — point de retour confirmé (26/11/2026)
[USER STATED] Le formateur confirme avoir réalisé le snapshot ENV-01 avec succès après ADV-01. Nom proposé before-advanced-labs, nom effectivement choisi non confirmé ; restauration non testée. Autorise la poursuite des essais avancés dans le périmètre lab ; ne pas présenter comme preuve de restauration.
[DECISION] PostgreSQL 17.12-bookworm, image officielle avec tag de version explicite, digest exact à relever après pull. Réplication physique WAL asynchrone avec Primary/Standby sur deux nodes logiques et PVC distincts, test lecture de donnée et vues pg_stat_replication/pg_is_in_recovery. Pas de failover automatique ni HA physique. Références : https://hub.docker.com/_/postgres ; https://www.postgresql.org/docs/17/warm-standby.html ; https://www.postgresql.org/docs/17/app-pgbasebackup.html . Aucun secret réel, pas d'exposition publique. Helm non requis pour ce test.

## ADV-02b — acquisition et import de l'image (NEXT)
[PREPARED] Télécharger uniquement l'image officielle, relever digest résolu et taille, importer dans cluster lab existant. Aucun conteneur DB lancé, aucun PVC ou namespace supplémentaire, ne pas toucher CloudShop. Le tag est explicite mais pas immuable ; enregistrer digest observé. Le contrôle Node.status.images peut être différé ; si absent ne pas réimporter automatiquement. Pas de mesure de pic à cette étape.
```bash
(
  set -e
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  image=postgres:17.12-bookworm

  time docker pull "$image"

  docker image inspect "$image" --format 'ID={{.Id}} ARCH={{.Architecture}} DIGESTS={{json .RepoDigests}} SIZE_BYTES={{.Size}}'

  time k3d image import "$image" -c cloudshop-k8s

  for node in $(kubectl get nodes -o name); do
    echo "=== $node ==="
    kubectl get "$node" -o jsonpath='{range .status.images[*].names[*]}{.}{"\n"}{end}' | grep -F postgres || true
  done

  free -h
  df -h /
)
```
Attendu : pull et import réussis, architecture amd64, digest, image postgres visible sur les trois nodes après convergence ; ressources hôte relevées. Si erreur, transmettre sortie complète et ne pas rejouer aveuglément. Suite : préparer manifests Primary, Standby, credentials de lab générés localement et non archivés, puis valider réplication réelle et mesurer ressources. Aucun PASS de DB avant preuves.


## ADV-02b — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-02b EXECUTED_FAIL (pull PASS, import FAIL) : postgres:17.12-bookworm, Docker ID et RepoDigest sha256:1eff563f6c868b9b433566e9f3cf6e5c79fbd3b95bf70ec7277d376cdbfc50d7, amd64, 645702340 octets, pull 22.352s. Import 102.737s : erreur sur les trois nodes, code 1 des processus internes, content digest sha256:ef7063654dfa61c01abbc76123da77b79483f8b481a7dbd5dc43d1bd47d386d5 not found ; k3d imprime malgré cela Successfully imported et le bloc continue. Aucun postgres dans Node.status.images à ce relevé. RAM 7.8Gi total/1.8Gi used/6.0Gi available, swap 974Mi total/0 utilisé (précédemment 0 total, cause non établie), disque 97G/6.5G used/86G available. Différence disque ~1.1G arrondie, non attribuable exclusivement à l'image ; pas de pic mesuré. Aucun DB déployé.

## ADV-02b-fix1 — import ciblé sur server-0 (NEXT)
[PROPOSAL] ADV-02b-fix1 : vérifier DriverStatus Docker et le binaire ctr directement (les anciennes commandes k3s ctr échouaient), puis importer uniquement linux/amd64 sur server-0 via docker save --platform et ctr sans --all-platforms, avec pipefail et contrôle indépendant. Aucun redémarrage, changement réseau, nettoyage ni déploiement DB. Hypothèse index multi-plateforme incomplet avec containerd image store, cohérente avec https://github.com/k3d-io/k3d/issues/1538 et https://docs.docker.com/reference/cli/docker/image/save/ ; cause locale non démontrée. Les deux autres nodes attendent le résultat.
```bash
(
  set -euo pipefail
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
  image=postgres:17.12-bookworm
  node=k3d-cloudshop-k8s-server-0
  test "$(docker image inspect "$image" --format '{{.Id}}')" = "sha256:1eff563f6c868b9b433566e9f3cf6e5c79fbd3b95bf70ec7277d376cdbfc50d7"
  docker info --format 'Driver={{.Driver}} DriverStatus={{json .DriverStatus}}'
  docker exec "$node" ctr version
  docker exec "$node" ctr -n k8s.io images ls | awk 'NR==1 || /postgres/'
  time docker image save --platform=linux/amd64 "$image" | docker exec -i "$node" ctr -n k8s.io images import --platform linux/amd64 -
  docker exec "$node" ctr -n k8s.io images ls | grep -F 'docker.io/library/postgres:17.12-bookworm'
  free -h
  df -h /
)
```
Attendu : commandes directes ctr fonctionnelles ; import sans erreur et référence postgres:17.12-bookworm présente sur server-0. Le digest de manifeste amd64 peut différer de l'index Docker multi-plateforme ; vérifier au besoin avant déploiement. Une entrée ctr ne prouve pas encore la capacité d'exécuter le conteneur. En cas d'échec, transmettre la sortie, ne pas relancer ni nettoyer. Aucune réplication ni capacité finale validée.


## ADV-02b-fix1 — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-02b-fix1 EXECUTED_PASS sur server-0 : Docker Driver=overlayfs, DriverStatus driver-type io.containerd.snapshotter.v1 ; ctr direct client/serveur v2.2.3-k3s1. Import linux/amd64 via docker image save --platform et ctr en 25.408s, référence docker.io/library/postgres:17.12-bookworm, manifeste OCI sha256:c7a16500f728a9c09731e772f228ee7a29615585e8019772f05b620522f62d03, 155.0 MiB, label io.cri-containerd.image=managed. RAM 1.8Gi used/5.9Gi available, swap 974Mi/0 used, disque 6.7G used/86G available. Hypothèse multi-plateforme renforcée, cause exacte du digest absent non démontrée ; taille ctr et taille Docker non directement comparables. Pas de preuve d'exécution DB, agents non encore corrigés.

## ADV-02b-fix2 — import des deux agents (NEXT)
[PREPARED] ADV-02b-fix2 : appliquer séquentiellement la même méthode aux agents 0 et 1 sans nouveau pull ni réimport du server ; vérifier référence/digest OCI/plateforme dans les trois stores ctr, état nodes et ressources. Aucun nouveau workload, pas de suppression ni changement réseau. Node.status.images informatif (délai/liste limitée).
```bash
(
  set -euo pipefail
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  image=postgres:17.12-bookworm
  ref=docker.io/library/postgres:17.12-bookworm
  digest=sha256:c7a16500f728a9c09731e772f228ee7a29615585e8019772f05b620522f62d03
  test "$(docker image inspect "$image" --format '{{.Id}}')" = "sha256:1eff563f6c868b9b433566e9f3cf6e5c79fbd3b95bf70ec7277d376cdbfc50d7"

  for agent in agent-0 agent-1; do
    node="k3d-cloudshop-k8s-$agent"
    echo "=== IMPORT $node ==="
    time docker image save --platform=linux/amd64 "$image" \
      | docker exec -i "$node" ctr -n k8s.io images import --platform linux/amd64 -
    docker exec "$node" ctr -n k8s.io images ls \
      | grep -F "$ref" | grep -F "$digest" | grep -F 'linux/amd64'
  done

  for suffix in server-0 agent-0 agent-1; do
    node="k3d-cloudshop-k8s-$suffix"
    echo "=== VERIFY $node ==="
    docker exec "$node" ctr -n k8s.io images ls \
      | grep -F "$ref" | grep -F "$digest" | grep -F 'linux/amd64'
  done

  kubectl get nodes
  kubectl get pods -n cloudshop -o wide
  free -h
  df -h /
)
```
Attendu : deux imports sans erreur et trois références exactes avec le même digest et linux/amd64, nodes Ready, CloudShop conservé, mesures hôte. En cas d'échec, transmettre sortie sans relancer aveuglément. Suite après preuve : préparer manifeste PostgreSQL Primary/Standby et test de réplication.
