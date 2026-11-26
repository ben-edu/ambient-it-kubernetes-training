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


## ADV-02b-fix2 — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-02b-fix2 EXECUTED_PASS : imports agent-0 18.879s, agent-1 27.855s, trois stores ctr référence docker.io/library/postgres:17.12-bookworm, manifeste sha256:c7a16500f728a9c09731e772f228ee7a29615585e8019772f05b620522f62d03, linux/amd64, 155MiB, label managed. Trois nodes Ready v1.35.5+k3s1, Catalogue s6njg et Commandes 2bpmq/4jff9/7cmsq Running 1/1, zéro restart. RAM 1.8Gi used/5.9Gi available, swap 974Mi/0 used, disque 7.9G used/85G avail. ADV-02b acquisition/distribution EXECUTED_PASS après correction ; échec initial conservé. Pas de pic ni exécution PostgreSQL observés.

## ADV-02c — Primary PostgreSQL (NEXT)
[PREPARED] ADV-02c : Primary seul sur agent-0, namespace cloudshop-db, StatefulSet/Service headless/PVC 2Gi local-path, credentials lab générés localement, rôle replication et pg_hba SCRAM limité au PodCIDR agent-1 (assertion avant mutation). Image déjà importée avec Never. Ressources proposées 100m/128Mi requests, 500m/512Mi limits, shared_buffers 64MB ; non benchmarkées. Aucun accès public, pas de TLS DB (lab isolé), pas de modification CloudShop. Standby sur agent-1 ensuite, pas de réplication revendiquée avant preuve. Manifest versionné labs/day-03/kubernetes/postgres-primary.yaml ; sources PostgreSQL 17 warm-standby, runtime-config-replication et README image officielle.
[Manifest](../labs/day-03/kubernetes/postgres-primary.yaml) fixé au commit 0b26056afe59919361931c5ac6d1c5e2d89aad3a, blob 5c4eae41be6c9b2a75618cadbd445da1066cdf99. Fetch Git sans modifier le checkout ; secrets jamais affichés, fichiers temporaires privés supprimés à la sortie. Si namespace existe, arrêt sans réinitialisation ; ne pas rejouer aveuglément (initdb scripts seulement sur PGDATA vierge). PVC reclaim Delete : aucune suppression automatique. Références https://www.postgresql.org/docs/17/warm-standby.html ; https://www.postgresql.org/docs/17/runtime-config-replication.html ; https://github.com/docker-library/docs/blob/master/postgres/README.md .
```bash
(
  set -euo pipefail
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
  test "$(kubectl get node k3d-cloudshop-k8s-agent-1 -o jsonpath='{.spec.podCIDR}')" = "10.42.3.0/24"
  command -v openssl >/dev/null

  repo="$HOME/ambient-it-kubernetes-training"
  git -C "$repo" -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" fetch origin main

  umask 077
  tmp=$(mktemp -d)
  trap 'rm -f "$tmp/primary.yaml" "$tmp/admin-password" "$tmp/replication-password"; rmdir "$tmp"' EXIT
  git -C "$repo" show 0b26056afe59919361931c5ac6d1c5e2d89aad3a:labs/day-03/kubernetes/postgres-primary.yaml > "$tmp/primary.yaml"
  test "$(git hash-object "$tmp/primary.yaml")" = "5c4eae41be6c9b2a75618cadbd445da1066cdf99"

  openssl rand -hex 24 | tr -d '\n' > "$tmp/admin-password"
  openssl rand -hex 24 | tr -d '\n' > "$tmp/replication-password"

  kubectl create namespace cloudshop-db
  kubectl -n cloudshop-db create secret generic pg-lab-auth \
    --from-file=admin-password="$tmp/admin-password" \
    --from-file=replication-password="$tmp/replication-password"

  time (
    kubectl apply -f "$tmp/primary.yaml"
    kubectl -n cloudshop-db rollout status statefulset/pg-primary --timeout=180s
  )

  kubectl -n cloudshop-db get pods,pvc,svc -o wide
  kubectl -n cloudshop-db exec pg-primary-0 -- psql -X -U postgres -d cloudshop -v ON_ERROR_STOP=1 -c "SELECT version(), pg_is_in_recovery();"
  kubectl -n cloudshop-db exec pg-primary-0 -- psql -X -U postgres -d cloudshop -v ON_ERROR_STOP=1 -c "SELECT rolname, rolcanlogin, rolreplication FROM pg_roles WHERE rolname='replicator';"
  kubectl -n cloudshop-db exec pg-primary-0 -- psql -X -U postgres -d cloudshop -v ON_ERROR_STOP=1 -c "SELECT type, database, user_name, address, auth_method, error FROM pg_hba_file_rules WHERE 'replicator'=ANY(user_name);"
  kubectl -n cloudshop-db exec pg-primary-0 -- psql -X -U postgres -d cloudshop -v ON_ERROR_STOP=1 -c "SHOW wal_level;"
  kubectl top pods -n cloudshop-db || true
  free -h
  df -h /
)
```
Attendu : pg-primary-0 Ready sur agent-0, PVC Bound, PostgreSQL 17.12, pg_is_in_recovery=f, replicator login/replication=t, règle hba SCRAM sans erreur, wal_level=replica. Temps apply+rollout (pas coupure), ressources instantanées ; top peut être indisponible si pod récent. Transmettre sorties sans secrets ; aucun reset automatique. Si succès, préparer Standby via pg_basebackup et preuve WAL sur donnée écrite après bootstrap.


## ADV-02c — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-02c EXECUTED_PASS : fetch origin/main d21b633, namespace cloudshop-db, Secret pg-lab-auth, ConfigMap, Service headless et StatefulSet créés ; apply+rollout 15.292s. pg-primary-0 Ready 1/1 sur agent-0, IP10.42.1.8, zéro restart ; PVC data-pg-primary-0 Bound 2Gi RWO local-path, PV pvc-9cc880e1-75b8-4181-8922-3ce7caffa934. PostgreSQL 17.12 Debian amd64, pg_is_in_recovery=f, rôle replicator login=t replication=t, pg_hba_file_rules replication/replicator/10.42.3.0/scram-sha-256 sans erreur, wal_level replica. top pods metrics not available yet ; hôte 1.9Gi used/5.9Gi available, swap 974Mi/0 used, disque 7.9G used/85G avail. Aucun secret transmis. Pas de Standby ni réplication observés.

## ADV-02d — Standby et preuve de réplication (NEXT)
[PREPARED] ADV-02d : Standby agent-1, StatefulSet/PVC indépendant 2Gi local-path, Service headless, initContainer pg_basebackup -X stream -R sur PVC staging puis renommage, passfile 0600 dans emptyDir RAM à partir du Secret existant, jamais affiché ; bootstrap préserve standby existant et refuse état partiel. Pas de TLS ni failover automatique/slot permanent, wal_keep_size 64MB (lab faible charge seulement), pas de HA hôte. Vérifier deux vues streaming puis écriture post-bootstrap et lecture Standby avec délai borné. Mesurer ressources. Manifest labs/day-03/kubernetes/postgres-standby.yaml, image Never, limites proposées identiques au Primary.
[Manifest](../labs/day-03/kubernetes/postgres-standby.yaml) commit cd908f2813095c010d6ef060239e627f566c7bcf, blob 6c01e8576290829ee62c6dab07b0ba57c152b5eb. Références https://www.postgresql.org/docs/17/app-pgbasebackup.html ; https://www.postgresql.org/docs/17/warm-standby.html ; https://www.postgresql.org/docs/17/libpq-pgpass.html . Aucun nettoyage automatique. Le marqueur aléatoire est une donnée de test non secrète. Les boucles vérifient convergence, ne mesurent pas précisément lag/indisponibilité. Si échec, transmettre sorties, ne pas recréer PVC ni relancer aveuglément.
```bash
(
  set -euo pipefail
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
  ns=cloudshop-db
  kubectl -n "$ns" wait --for=condition=Ready pod/pg-primary-0 --timeout=30s

  repo="$HOME/ambient-it-kubernetes-training"
  git -C "$repo" -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" fetch origin main
  tmp=$(mktemp)
  trap 'rm -f "$tmp"' EXIT
  git -C "$repo" show cd908f2813095c010d6ef060239e627f566c7bcf:labs/day-03/kubernetes/postgres-standby.yaml > "$tmp"
  test "$(git hash-object "$tmp")" = "6c01e8576290829ee62c6dab07b0ba57c152b5eb"

  time (
    kubectl apply -f "$tmp"
    kubectl -n "$ns" rollout status statefulset/pg-standby --timeout=240s
  )

  kubectl -n "$ns" logs pg-standby-0 -c bootstrap --tail=10
  kubectl -n "$ns" get pods,pvc,svc -o wide

  sql() {
    local pod=$1
    shift
    kubectl -n "$ns" exec "$pod" -c postgres -- psql -X -U postgres -d cloudshop -v ON_ERROR_STOP=1 "$@"
  }

  test "$(sql pg-primary-0 -Atc 'SELECT pg_is_in_recovery();')" = f
  test "$(sql pg-standby-0 -Atc 'SELECT pg_is_in_recovery();')" = t

  streaming=""
  for i in $(seq 1 30); do
    streaming=$(sql pg-primary-0 -Atc "SELECT state FROM pg_stat_replication WHERE application_name='cloudshop-standby';" || true)
    if [ "$streaming" = streaming ]; then break; fi
    sleep 2
  done
  test "$streaming" = streaming
  test "$(sql pg-standby-0 -Atc 'SELECT status FROM pg_stat_wal_receiver;')" = streaming

  sql pg-primary-0 -c "SELECT application_name, client_addr, state, sync_state FROM pg_stat_replication;"
  sql pg-standby-0 -c "SELECT status, sender_host, sender_port FROM pg_stat_wal_receiver;"

  marker="CLOUDSHOP-$(openssl rand -hex 8)"
  sql pg-primary-0 -c "CREATE TABLE IF NOT EXISTS replication_probe (marker text PRIMARY KEY); INSERT INTO replication_probe VALUES ('$marker');"

  result=""
  for i in $(seq 1 30); do
    result=$(sql pg-standby-0 -Atc "SELECT marker FROM replication_probe WHERE marker='$marker';" 2>/dev/null || true)
    if [ "$result" = "$marker" ]; then break; fi
    sleep 2
  done
  test "$result" = "$marker"
  printf 'PRIMARY_MARKER=%s\nSTANDBY_MARKER=%s\nREPLICATION_DATA_PASS\n' "$marker" "$result"

  kubectl top pods -n "$ns" || true
  free -h
  df -h /
)
```
Attendu : deux pods Ready sur agents distincts, deux PVC Bound distincts, pg_is_in_recovery f/t, état streaming des deux côtés, async attendu, marqueur inséré après bootstrap identique sur Standby, REPLICATION_DATA_PASS, métriques et ressources. Pas de preuve de failover, de résilience hôte ni de réplication synchrone. P5/P6 ouverts.


## ADV-02d — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-02d EXECUTED_PASS : apply+rollout 14.320s, pg_basebackup 30903 kB et Base backup complete. Primary 10.42.1.8 agent-0, Standby 10.42.3.11 agent-1, deux Pods Ready 1/1 zéro restart ; PVC distincts 2Gi RWO local-path, PV Primary pvc-9cc880e1-75b8-4181-8922-3ce7caffa934 et Standby pvc-4c43f81b-953b-44eb-bd56-53064d337175. Assertions recovery f/t franchies selon poursuite du bloc ; pg_stat_replication cloudshop-standby streaming/async client 10.42.3.11, pg_stat_wal_receiver streaming depuis pg-primary.cloudshop-db.svc.cluster.local:5432. CREATE TABLE/INSERT 0 1 après bootstrap, marqueur CLOUDSHOP-8031dd10907f895f identique Primary/Standby, REPLICATION_DATA_PASS. top Primary 19m/31Mi, métrique Standby non disponible au relevé ; hôte 1.9Gi used/5.9Gi available, swap 974Mi/0 used, disque 8.0G used/85G avail. Réplication physique asynchrone réelle validée à faible charge, pas failover, HA hôte, mesure de lag ou pic, reset/replay non testés. Préserver les deux DB et CloudShop.

## ADV-03a — installation Argo CD non-HA (NEXT)
[PROPOSAL/PREPARED] ADV-03a : installer Argo CD non-HA v3.6.3 dans ENV-01 cloudshop-k8s, pour mesurer charge cumulée et préparer T02-H, plutôt que réutiliser ENV-02 non auditée. Version fixée d'après releases officielles https://github.com/argoproj/argo-cd/releases ; manifeste https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.3/manifests/install.yaml ; documentation https://argo-cd.readthedocs.io/en/stable/getting_started/ . Installer namespace argocd seulement si absent et CRD argoproj.io absentes, marge RAM disponible >=3Gi (garde-fou proposé, non minimum officiel), pas d'exposition externe ni accès Git privé à ce stade ; pas de force-conflicts. Snapshot déjà déclaré avant ADV-02, restauration non testée ; installation crée ressources cluster-scoped/RBAC, exclusivement lab. Ensuite AppProject restreint + dépôt démo lecture seule dédié, commit→sync→app ; aucune clé existante copiée sans validation. Aucun PASS GitOps anticipé.
```bash
(
  set -euo pipefail
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
  test "$(kubectl get nodes --no-headers | wc -l)" -eq 3
  test -z "$(kubectl get namespace argocd --ignore-not-found -o name)"
  test -z "$(kubectl get crd -o name | grep -F '.argoproj.io' || true)"
  awk '/^MemAvailable:/ {exit !($2 >= 3*1024*1024)}' /proc/meminfo

  free -h
  df -h /
  kubectl top pods -n cloudshop-db || true

  tmp=$(mktemp)
  trap 'rm -f "$tmp"' EXIT
  curl --fail --silent --show-error --location --max-time 120 \
    https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.3/manifests/install.yaml \
    -o "$tmp"
  test -s "$tmp"
  sha256sum "$tmp"

  kubectl create namespace argocd
  time (
    kubectl apply --server-side -n argocd -f "$tmp"
    kubectl -n argocd rollout status deployment --timeout=300s
    kubectl -n argocd rollout status statefulset --timeout=300s
  )

  kubectl -n argocd get pods,svc -o wide
  kubectl get pods -n cloudshop-db -o wide
  kubectl get pods -n cloudshop -o wide
  kubectl top pods -n argocd || true
  kubectl top pods -n cloudshop-db || true
  free -h
  df -h /
  vmstat 1 3
)
```
Attendu : composants Argo CD disponibles, services internes seulement, CloudShop/DB préservés, temps et ressources. En cas d'échec arrêter et diagnostiquer sans suppression ou relance aveugle ; ne pas montrer les secrets. Métriques instantanées, pas de pic. Rollback via snapshot déclaré (restauration non testée), aucune restauration sans accord. P4/P5/P6 ouverts.


## ADV-03a — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-03a EXECUTED_PASS installation/disponibilité : apply+rollouts 161.231s ; sept Pods Argo CD Ready 1/1 Running, zéro restart, répartis sur trois nodes ; neuf Services ClusterIP dont controller headless, aucune exposition externe observée. CloudShop quatre Pods et PostgreSQL deux Pods Ready, mêmes noms/IP, zéro restart. top Argo partiel : application-controller 12m/24Mi, applicationset 1m/24Mi, notifications 1m/24Mi, repo-server 1m/25Mi, server 1m/43Mi (140Mi/16m pour cinq Pods seulement, Dex/Redis absents du relevé). PostgreSQL Primary 15m/34Mi, Standby 15m/15Mi. Hôte 2.3Gi used/5.5Gi available, swap 974Mi total/1Mi used, disque 12G used/81G avail ; vmstat idle 97/95/81%, wa 1/0/9%, si/so 0 (première ligne moyenne boot). Delta arrondi vs ADV-02d 0.4Gi RAM/4G disque, non isolé, aucun pic. SHA manifeste et image version effective non inclus dans extrait ; v3.6.3 était la cible du protocole, non vérifiée. Pas de GitOps ni sync démontrés.

## ADV-03b — dépôt GitOps isolé et accès lecture seule (NEXT)
[PREPARED] ADV-03b : créer dépôt GitHub privé de démonstration distinct ben-edu/cloudshop-gitops-lab (nom proposé), sans données formateur, et Deploy Key Ed25519 dédiée en lecture seule. Le formateur crée dépôt avec README et ajoute uniquement clé publique via Settings > Deploy keys, Allow write access désactivé ; aucun secret transmis ni ancienne clé réutilisée. Le dépôt principal reste référentiel canonique des manifests/protocole ; dépôt démo est cible GitOps jetable. Connecteur GitHub ne fournit pas création de dépôt/Deploy Key dans les actions disponibles. Relever images Argo et état DB en lecture seule, générer clé locale uniquement si absente, vérifier accès SSH par ls-remote avec StrictHostKeyChecking=yes (known_hosts déjà vérifié PREP-01b, sinon arrêter). Pas de Secret Argo ni Application avant preuve. Références https://argo-cd.readthedocs.io/en/stable/user-guide/private-repositories/ et https://argo-cd.readthedocs.io/en/stable/operator-manual/declarative-setup/.
```bash
(
  set -euo pipefail
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"

  kubectl -n argocd get deployment argocd-server \
    -o jsonpath='{.spec.template.spec.containers[0].image}{"\n"}'

  kubectl -n cloudshop-db exec pg-primary-0 -- psql -X -U postgres -d cloudshop -c "SELECT application_name,state,sync_state FROM pg_stat_replication;"

  umask 077
  mkdir -p "$HOME/.ssh"
  key="$HOME/.ssh/cloudshop_argocd_lab"
  if [ ! -e "$key" ] && [ ! -e "$key.pub" ]; then
    ssh-keygen -t ed25519 -N '' -C 'cloudshop-argocd-lab-readonly' -f "$key"
  fi
  test -f "$key" && test -f "$key.pub"
  cat "$key.pub"
)
```
Créer le dépôt privé avec README (main), ajouter la clé publique seulement, puis vérifier :
```bash
GIT_SSH_COMMAND="ssh -i $HOME/.ssh/cloudshop_argocd_lab -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o BatchMode=yes" git ls-remote --exit-code git@github.com:ben-edu/cloudshop-gitops-lab.git refs/heads/main
```
Attendu : image Argo et état DB relevés, ls-remote retourne SHA et refs/heads/main ; ne pas envoyer clé privée ni afficher Secret. Si échec, diagnostic sans désactiver vérification hôte. Ensuite préparer manifests CloudShop démo, AppProject et Application, enregistrer Secret repository local, vérifier commit→sync→rollout. P4/P6 ouverts.


## ADV-03b — accès SSH refusé (26/11/2026)
[OBSERVED 26/11/2026] ADV-03b EXECUTED_FAIL accès SSH : image déclarée du Deployment argocd-server quay.io/argoproj/argocd:v3.6.3, PostgreSQL toujours streaming/async. Paire Ed25519 dédiée créée dans ~/.ssh/cloudshop_argocd_lab et .pub ; aucune clé privée transmise. git ls-remote avec identité dédiée, BatchMode et StrictHostKeyChecking échoue Permission denied (publickey). Connecteur GitHub get_repo ben-edu/cloudshop-gitops-lab retourne 404 : existence ou autorisation du connecteur non confirmées ; ne pas conclure dépôt inexistant. Enregistrement effectif de la Deploy Key non attesté. Aucun Secret Argo ni Application créés.

## ADV-03b-fix1 — vérification du dépôt et de la Deploy Key (NEXT)
[PREPARED] ADV-03b-fix1 : vérifier dans le navigateur authentifié l'existence du dépôt privé, main et README ; vérifier Settings > Deploy keys, ajouter la clé publique existante en lecture seule si absente, comparer empreinte avec ssh-keygen -lf ~/.ssh/cloudshop_argocd_lab.pub. Autoriser séparément le dépôt dans l'installation GitHub connectée à ChatGPT si accès non accordé. Ne pas régénérer clé, ne pas activer write access, ne pas changer known_hosts. Retester git ls-remote avec la même identité ; si échec, diagnostic SSH ciblé. Aucun changement cluster.
```bash
ssh-keygen -lf "$HOME/.ssh/cloudshop_argocd_lab.pub"
GIT_SSH_COMMAND="ssh -i $HOME/.ssh/cloudshop_argocd_lab -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o BatchMode=yes" git ls-remote --exit-code git@github.com:ben-edu/cloudshop-gitops-lab.git refs/heads/main
```
Attendu SHA et refs/heads/main. Ne pas transmettre de clé privée. P4/P6 ouverts.


## ADV-03b-fix1 — dépôt accessible mais vide (26/11/2026)
[OBSERVED 26/11/2026] ADV-03b-fix1 : git ls-remote avec identité dédiée ne produit ni erreur SSH ni SHA dans la sortie fournie ; code retour non relevé, accès lecture main non validé. Connecteur get_repo confirme ben-edu/cloudshop-gitops-lab accessible admin/pull/push, visibilité public, size 0, default_branch main ; fetch README.md ref main retourne 404 « This repository is empty. ». Dépôt créé et accès connecteur rétabli ; aucun commit initial. Ne pas conclure PASS SSH sur sortie vide. Aucun fichier écrit dans dépôt public, aucun changement cluster.

## ADV-03b-fix2 — dépôt privé et premier commit (NEXT)
[PREPARED] ADV-03b-fix2 : formateur passe dépôt démo en privé via Settings > General > Danger Zone > Change repository visibility, conformément au choix initial, crée README initial sur main (ou autorise initialisation via connecteur après confirmation visibilité privée), puis vérifie ls-remote avec même clé et code retour. Ne pas régénérer de clé. Ne pas publier ressources privées. Après SHA + exit 0 et contrôle connecteur privé, préparer manifests GitOps isolés.
```bash
GIT_SSH_COMMAND="ssh -i $HOME/.ssh/cloudshop_argocd_lab -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o BatchMode=yes" \
git ls-remote --exit-code git@github.com:ben-edu/cloudshop-gitops-lab.git refs/heads/main
printf 'EXIT_CODE=%s\n' "$?"
```
Attendu SHA refs/heads/main et EXIT_CODE=0. P4/P6 ouverts.


## ADV-03b-fix2 — accès confirmé, visibilité ouverte (26/11/2026)
[OBSERVED 26/11/2026] ADV-03b-fix2 : git ls-remote avec identité dédiée retourne 1e2478b68231710de5e68c17d5aa86ccb79975f1 refs/heads/main, EXIT_CODE=0. Accès SSH lecture EXECUTED_PASS, branche initialisée ; connecteur get_repo confirme droits admin/pull/push et visibilité toujours public, fetch README.md main réussi. Visibilité privée non confirmée ; aucune écriture dans dépôt démo public, aucun changement cluster. Le choix initial privé reste en vigueur tant que le formateur ne décide pas explicitement autrement.

## ADV-03c-prep — manifests GitOps canoniques préparés (NEXT)
[PREPARED] ADV-03c-prep : manifests canoniques créés et relus : labs/day-02/gitops/workload/commandes.yaml (Deployment 1 replica + Service ClusterIP, image déjà importée Never, readiness /health ; commit 6c1459a6056bc4cb7e0098e958b536f5dfa6c0d7) ; labs/day-02/gitops/bootstrap/argocd-cloudshop.yaml (AppProject limité à dépôt SSH et namespace cloudshop-gitops, whitelist Deployment/Service, pas de ressources cluster, Application main/workloads auto-sync selfHeal true prune false ; commit a6d4c65efaa09d312390e7b66eed8e642bccd8cd). Aucun secret dans Git. Choix démonstration scale 1→2 via commit, puis vérification SHA, sync/health et replicas Ready. Manifests non exécutés. NEXT après confirmation visibilité privée (ou décision explicite de garder public pour seuls manifests non sensibles) : publier workload sous workloads/commandes.yaml dans dépôt démo, créer namespace/Secret repository local dédié, appliquer bootstrap ; pas d'écriture dans namespaces existants. Pas de répétition de ls-remote avant changement pertinent.


[DECISION 26/11/2026] Le formateur confirme explicitement que ben-edu/cloudshop-gitops-lab reste public. Seuls les manifests de démonstration non sensibles peuvent y être publiés ; dépôt canonique privé, supports formateur, corrigés et secrets exclus. Accès SSH déjà EXECUTED_PASS ; ne pas répéter sans changement pertinent.
[PREPARED] NEXT ADV-03c : publier uniquement workloads/commandes.yaml non sensible depuis le manifeste canonique, puis préparer bootstrap AppProject/Application et Secret SSH local. Aucun secret dans dépôt public.


## ADV-03c — bootstrap initial GitOps (NEXT)
[OBSERVED 26/11/2026] ADV-03c préparation : dépôt public ben-edu/cloudshop-gitops-lab confirmé ; publication unique de workloads/commandes.yaml non sensible depuis source canonique, commit 70d6dfd50ce2437d1be3be759346b0ee83a65740, blob 8c73f2ada9d30be50d0a1831d98817dc4700d259, contenu relu identique. Aucun secret ni support formateur publié.
[PREPARED] ADV-03c : script labs/day-02/gitops/bootstrap/prepare-env01.sh (commit 430340e50425bfeb7702aefc9370b1680587a940, blob 80ab4e273bb6802d0c02da1638d39b0f220df3c9) vérifié par relecture, non exécuté. Contrôle endpoint/nodes/absence ressources et known_hosts GitHub préinstallé Argo CD ; création namespace cloudshop-gitops et Secret repository dédié limité au projet dans argocd à partir de clé locale existante, jamais affichée ; bootstrap AppProject/Application ; seul Argo CD applique workload depuis Git. Vérifier révision exacte initiale, Synced Healthy, 1 replica Ready et état ressources existantes. SSH conservé pour tester le mécanisme authentifié malgré repo public. Aucun changement known_hosts ni accès externe ; si erreur, ne pas relancer ni supprimer ; réconciliation ciblée. Script PREP lié à ENV-01, pas encore automatisation générique 5 VM.
```bash
(
  set -euo pipefail
  repo="$HOME/ambient-it-kubernetes-training"
  git -C "$repo" -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" fetch origin main
  script=$(mktemp)
  trap 'rm -f "$script"' EXIT
  git -C "$repo" show 430340e50425bfeb7702aefc9370b1680587a940:labs/day-02/gitops/bootstrap/prepare-env01.sh > "$script"
  test "$(git hash-object "$script")" = "80ab4e273bb6802d0c02da1638d39b0f220df3c9"
  bash "$script"
)
```
Attendu : GITOPS_INITIAL_PASS, révision 70d6dfd... Synced Healthy, Deployment 1/1, Service interne, CloudShop et DB préservés, mesures. Ensuite commit 1→2 dans dépôt démo, preuve auto-sync sans kubectl apply du workload. Ne pas confondre bootstrap initial et preuve de changement Git.


## ADV-03c — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-03c EXECUTED_PASS : namespace cloudshop-gitops, Secret repository dédié, AppProject et Application créés ; révision 70d6dfd50ce2437d1be3be759346b0ee83a65740 Synced Progressing puis Synced Healthy, rollout 10.592s, Deployment commandes 1/1 Ready, pod hqh82 agent-1 IP10.42.3.14 zéro restart, Service ClusterIP 10.43.73.56:8080. GITOPS_INITIAL_PASS. CloudShop 4 et DB 2 pods Ready sans restart. top sept Pods Argo : controller 1m/31Mi, applicationset 1m/26Mi, dex 1m/50Mi, notifications 1m/25Mi, redis 2m/9Mi, repo-server 6m/27Mi, server 1m/31Mi ; total instantané 13m/199Mi. Métrique nouveau workload indisponible. Hôte 2.6Gi used/5.1Gi available, swap 1Mi used, disque 12G used/81G avail. Pas de mesure de pic ni de changement Git post-bootstrap à cette preuve.

## ADV-03d — changement Git et auto-sync (NEXT)
[OBSERVED/PREPARED 26/11/2026] ADV-03d : connecteur GitHub a modifié uniquement replicas 1→2 dans dépôt public ben-edu/cloudshop-gitops-lab workloads/commandes.yaml ; commit fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241, blob 717b22fa58c1eceb6ad1a6efa65e067b3418f475, relu identique au manifeste initial sauf replicas. Aucun kubectl apply/scale/refresh manuel. Vérifier auto-sync par lecture seule, révision exacte et deux replicas Ready/Available. La source canonique initiale reste à 1 ; rejouer bootstrap initial exige réinitialiser la révision du dépôt démo ou adapter expected au scénario, ne pas relancer tel quel. Pas de mesure exacte commit→sync (commit déjà réalisé, polling peut commencer après convergence). Retour à 1 par nouveau commit seulement si nécessaire/validé. Aucune modification du lab par connecteur.
```bash
(
  set -euo pipefail
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  test "$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')" = "https://127.0.0.1:16443"
  ns=cloudshop-gitops
  expected=fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241
  state=""
  time (
    for i in $(seq 1 60); do
      state=$(kubectl -n argocd get applications.argoproj.io cloudshop-gitops -o jsonpath='{.status.sync.revision}{" "}{.status.sync.status}{" "}{.status.health.status}')
      echo "ARGO_STATE=$state"
      if [ "$state" = "$expected Synced Healthy" ]; then break; fi
      sleep 5
    done
    test "$state" = "$expected Synced Healthy"
  )
  kubectl -n "$ns" rollout status deployment/commandes --timeout=60s
  test "$(kubectl -n "$ns" get deployment commandes -o jsonpath='{.spec.replicas} {.status.readyReplicas} {.status.availableReplicas}')" = "2 2 2"
  kubectl -n "$ns" get deployment,pods,svc -o wide
  kubectl -n argocd get applications.argoproj.io cloudshop-gitops
  kubectl -n cloudshop-db get pods
  kubectl -n cloudshop get pods
  kubectl top pods -n "$ns" || true
  free -h
  df -h /
  echo GITOPS_AUTO_SYNC_PASS
)
```
Attendu GITOPS_AUTO_SYNC_PASS. Si attente expire, transmettre sortie sans relancer ni forcer sync. Ensuite priorité logging distribué/Fluentd.


## ADV-03d — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-03d EXECUTED_PASS : lecture seule, ancienne révision 70d6dfd Synced Healthy, nouvelle fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241 OutOfSync Healthy puis Synced Healthy, attente 55.908s (pas latence commit→sync). Deployment commandes 2/2 Ready Available, ancien hqh82 agent-1 IP10.42.3.14, nouveau v6hg8 agent-0 IP10.42.1.11, zéro restart, Service inchangé 10.43.73.56:8080, GITOPS_AUTO_SYNC_PASS. Aucun apply/scale/refresh manuel du workload. CloudShop 4 et PostgreSQL 2 pods Running Ready sans restart. top workload partiel 1m/13Mi ancien Pod seul ; hôte 2.6Gi used/5.1Gi available, swap 1Mi used, disque 12G used/81G avail. T02-H/J2-17 preuve fonctionnelle essentielle validée, pas gate pédagogique ni mesure pic/reset.

## ADV-04a — Fluentd collecte distribuée (NEXT)
[PREPARED] ADV-04a Fluentd : manifeste labs/day-03/observability/fluentd.yaml commit 10443cc288826818222a58d9faa401ad265bd42e blob cf7cdf085adebfedfba107a40df71f9279d9dd99 ; script prepare-fluentd-env01.sh commit 184e6b135f84bb54066c2bfacdb173c541e92334 blob ba52008e55fbf8d24b82ac91d0549af4ebe1f209. Image Docker Official fluentd:v1.19.4-debian-1.0 selon https://hub.docker.com/_/fluentd ; docs https://docs.fluentd.org/input/tail et https://docs.fluentd.org/output/stdout. Namespace cloudshop-logging isolé, DaemonSet trois collecteurs (root lecture hostPath /var/log/pods, non privilégiés, capabilities supprimées, pas de token SA), Deployment receiver unique, ClusterIP TCP24224, aucune exposition publique. Collecte limitée par glob aux commandes cloudshop-gitops, ligne CRI brute + chemin source, buffer mémoire 8MiB drop_oldest_chunk/retry60s, pos_file emptyDir ; stockage via stdout receiver/logs kubelet, non durable ni moteur recherche, pas garantie zéro perte, pas TLS/auth du forward (lab isolé). Vérifier chemins réels avant mutation, pull amd64 et import ctr séquentiel, puis 3/3 collectors et réception centrale de deux requêtes HTTP404 synthétiques uniques émises sur deux nodes distincts, métriques. Pas de PASS avant sortie, pas de nettoyage automatique. Protocole PREP non encore générique, paramètres ressources proposés non benchmarkés.
```bash
(
  set -euo pipefail
  repo="$HOME/ambient-it-kubernetes-training"
  git -C "$repo" -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" fetch origin main
  script=$(mktemp)
  trap 'rm -f "$script"' EXIT
  git -C "$repo" show 184e6b135f84bb54066c2bfacdb173c541e92334:labs/day-03/observability/prepare-fluentd-env01.sh > "$script"
  test "$(git hash-object "$script")" = "ba52008e55fbf8d24b82ac91d0549af4ebe1f209"
  bash "$script"
)
```
Attendu FLUENTD_DISTRIBUTED_LOGS_PASS ; deux marqueurs distincts dans logs receiver, collectors 3/3. HTTP404 volontaire, pas incident applicatif. Si échec transmettre sortie, ne pas relancer/supprimer. Ensuite Prometheus/Grafana/OTel.


## ADV-04a — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-04a EXECUTED_PASS : chemins CRI réels vérifiés agents 0/1 ; pull Fluentd v1.19.4-debian-1.0 amd64 17.551s, Docker ID/RepoDigest sha256:fb4e1deac4edad76800a2106a83dedbb36b4b5595062675b8e7076f21ccc26e6 ; import ctr trois nodes 20.437/17.400/24.905s, manifeste identique sha256:2e3494d3cccefb4a76fa3bc362e9e6332161c3cee84e43075da8735c62244033, 75.9MiB. Apply+rollouts 18.426s, 3 collectors Ready sur trois nodes et receiver Ready server-0, zéro restart, Service ClusterIP TCP24224. Deux HTTP404 intentionnels générés sur hqh82 agent-1 et v6hg8 agent-0 ; receiver contient les deux marqueurs logging-probe-1795694397-6d097195 avec suffixes pods et source_path, status404, durées app 2.25/0.15ms, FLUENTD_DISTRIBUTED_LOGS_PASS. top collectors 2m/75Mi,118m/78Mi,103m/79Mi et receiver91m/75Mi, somme descriptive 314m/307Mi. CloudShop 4 et DB 2 Pods Ready zéro restart. Hôte avant 2.6Gi used/5.2Gi available, disque12G used/81G avail ; après 2.9Gi used/4.8Gi available, swap1.5Mi used, disque13G used/80G avail. Preuve collecte centrale T02-E/T03-D, stockage stdout kubelet non durable, pas recherche avancée, ni charge soutenue/peak/reset.

## ADV-05a — Prometheus et Grafana (NEXT)
[PREPARED] ADV-05a : stack légère Prometheus v3.13.5 + Grafana 12.4.16 versions fixées d'après releases https://github.com/prometheus/prometheus/releases et https://github.com/grafana/grafana/releases. Manifeste labs/day-03/observability/metrics.yaml commit 7843c0732827972b45aab095252c133527979f6e blob b54f6a65998f60476fb3a6d833c39178422553cc ; script prepare-metrics-env01.sh commit 0bb0c85080c2dba4d11c1573a8e9e04207c5d535 blob 5ccf86f6b66326e00e0e469f19c4413a7997ba82 ; relecture exacte, non exécutés. Namespace cloudshop-metrics, deux Deployments/ClusterIP, pulls kubelet IfNotPresent (pas trois imports), Prometheus scrape self/API Kubernetes avec CA et SA/RBAC GET /metrics seulement/Argo CD argocd-metrics:8082, pas nodes/proxy. Grafana datasource et dashboard trois panneaux provisionnés, admin secret local généré sans affichage, anonymous disabled. Port-forwards loopback temporaires, fermeture à sortie, preuve API trois UP, apiserver_request_total et argocd_app_info CloudShop + dashboard UID et query datasource Grafana ; rendu visuel navigateur reste à vérifier. CloudShop applicatif ne fournit pas /metrics ; aucune métrique métier ni kubelet/container revendiquée. TSDB retention6h/512MB et emptyDir1Gi, Grafana emptyDir512Mi, non durables ; limites proposées, pas sizing final. Références https://prometheus.io/docs/prometheus/latest/configuration/configuration/ ; https://argo-cd.readthedocs.io/en/stable/operator-manual/metrics/ ; https://grafana.com/docs/grafana/latest/administration/provisioning/. Aucun nettoyage automatique des ressources Kubernetes, ne pas rejouer aveuglément. Pas de Helm, pas de stack kube-prometheus-stack complète. T03-E/F et J3-08/10 visés ; visualisation unifiée logs/traces reste ouverte.
```bash
(
  set -euo pipefail
  repo="$HOME/ambient-it-kubernetes-training"
  git -C "$repo" -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" fetch origin main
  script=$(mktemp)
  trap 'rm -f "$script"' EXIT
  git -C "$repo" show 0bb0c85080c2dba4d11c1573a8e9e04207c5d535:labs/day-03/observability/prepare-metrics-env01.sh > "$script"
  test "$(git hash-object "$script")" = "5ccf86f6b66326e00e0e469f19c4413a7997ba82"
  bash "$script"
)
```
Attendu PROMETHEUS_GRAFANA_API_PASS. Si échec transmettre sorties sans secrets ; pas de relance aveugle. Après preuve, vérification visuelle ciblée Grafana et OpenTelemetry Operator.


## ADV-05a — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-05a EXECUTED_PASS (API): namespace cloudshop-metrics et RBAC dédié créés, Prometheus/Grafana Ready 1/1 zéro restart, apply+rollout 210.040s, ClusterIP 10.43.145.24:9090 et 10.43.92.176:3000. Grafana agent-1 imageID sha256:982fa6bf18cc38280a30bf08c3b673486067d4805b25a9d4756688a689a993c7 ; Prometheus server-0 imageID sha256:aafa9d694e6a883c02db516d9f6e5b84e14195f49a2a6456a4cca815edda72b9. Trois jobs UP=1, sum(apiserver_request_total)=211662, argocd_app_info cloudshop-gitops autosync_enabled true, Synced Healthy Succeeded, dashboard CloudShop — Kubernetes et GitOps 3 panels, requête up via datasource Grafana réussie, PROMETHEUS_GRAFANA_API_PASS. top Grafana11m/71Mi, Prometheus7m/138Mi (18m/209Mi). CloudShop 4, DB 2, Fluentd 4 Ready sans restart, Argo Synced Healthy. Hôte avant 3.0Gi used/4.8Gi available, 13G used/80G avail ; après 3.3Gi used/4.5Gi available, swap3Mi used, 14G used/79G avail ; vmstat idle97/93/91%, si/so0 (première ligne moyenne boot). T03-E preuve fonctionnelle ; T03-F datasource/API validée, rendu navigateur encore ouvert. Pas de métriques métier ni de stockage durable, charge/pics/reset non prouvés.

## ADV-06a — OpenTelemetry Operator et spans corrélés (NEXT)
[PREPARED] ADV-06a : cert-manager v1.21.3 (https://cert-manager.io/docs/installation/kubectl/ ; Kubernetes 1.35 dans plage 1.21, https://cert-manager.io/docs/releases/), OpenTelemetry Operator v0.162.0 (https://github.com/open-telemetry/opentelemetry-operator/releases/tag/v0.162.0), Collector core 0.162.0 (https://opentelemetry.io/docs/platforms/kubernetes/operator/). Versions fixées, téléchargement manifests officiels et SHA256 relevés avant mutation, server-side apply, contrôle absence namespaces/CRD et MemAvailable>=3Gi, attente webhooks par dry-run serveur. CR labs/day-03/observability/otel-collector.yaml commit 0ab35be28de1bc8c1a14bf0d02d2cadeb6d237c1 blob 892cc8de5b6ede80a0fbabb446505485eccbaae8 ; script prepare-otel-env01.sh commit ba6f1e197c44cbf7a3b80ca1884b20c1d5db41f7 blob 98462415b8ce0d43859f64cda3148f0f2002d476 relus identiques, non exécutés. CR OpenTelemetryCollector v1beta1 mode deployment dans cloudshop-tracing, Collector OTLP HTTP 4318 interne, memory_limiter/batch/debug, preuve ownerReference et deux spans client synthétiques même trace ID, enfant parentSpanId correspondant, liés à requête réelle HTTP200 /health depuis Pod CloudShop GitOps, acceptation OTLP et debug stdout. Aucun changement code CloudShop ni injection automatique ; pas de propagation serveur-à-serveur, backend traces durable ni intégration Grafana traces/logs. Pas d'auth OTLP interne, lab isolé. Installe ressources cluster-scoped CRD/RBAC/webhooks ; snapshot déclaré antérieurement, restauration non testée ; ne pas relancer/supprimer sans diagnostic. Rendu Grafana, instrumentation applicative réelle, corrélation interservices, visualisation unifiée, charge/pics/reset restent ouverts.
```bash
(
  set -euo pipefail
  repo="$HOME/ambient-it-kubernetes-training"
  git -C "$repo" -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" fetch origin main
  script=$(mktemp)
  trap 'rm -f "$script"' EXIT
  git -C "$repo" show ba6f1e197c44cbf7a3b80ca1884b20c1d5db41f7:labs/day-03/observability/prepare-otel-env01.sh > "$script"
  test "$(git hash-object "$script")" = "98462415b8ce0d43859f64cda3148f0f2002d476"
  bash "$script"
)
```
Attendu OTEL_OPERATOR_CORRELATED_SPANS_PASS, trace ID commun, parent/enfant, HTTP200, ownerReference CR et mesures. Si échec, envoyer sortie sans relancer. Ensuite vérification visuelle et capacité/reproductibilité.


## ADV-06a — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-06a EXECUTED_PASS : SHA256 manifests cert-manager c04a51295adda2b1a775146751f973e787190778c7f35180861d9678876e5c74, operator f3c325ea93b72f696b1682aba460b2c7bb9f8ea601b5510073c62dcb824669bb. Apply+rollouts 94.967s, cert-manager 3/3 Ready, operator 1/1 Ready, serving certificate Ready, CRD Established, OpenTelemetryCollector cloudshop-traces v0.162.0 managed 1/1 et ownerReference OpenTelemetryCollector cloudshop-traces ; collector agent-1 IP10.42.3.18, Service 10.43.246.83:4318 interne. HTTP200 et OTLP_ACCEPTED=2, trace b3762dfca11ae45553de8c09fae8d568, parent 68546bd229b0d63d, enfant 24bd27c0c1e76ed9 avec Parent ID égal au parent, deux noms et trace commune dans debug logs ; OTEL_OPERATOR_CORRELATED_SPANS_PASS. top cert-manager 1m/25Mi, cainjector1m/61Mi, webhook1m/11Mi, operator29m/23Mi (32m/120Mi partiels, collector absent), Grafana4m/98Mi, Prometheus6m/135Mi. CloudShop 4, DB 2, Fluentd 4 Ready zéro restart et Argo Synced Healthy. Hôte avant 3.3Gi used/4.5Gi available, 14G used/79G avail ; après 3.7Gi used/4.1Gi available, swap14Mi used, disque15G used/78G avail ; vmstat idle97/60/94%, wa1/30/2%, si/so0, première ligne moyenne boot. T03-G preuve Operator + spans client synthétiques liés à HTTP réel ; instrumentation interservices, stockage traces et visualisation unifiée non prouvés. Tous outils lourds actifs, pas gate capacité final ni pédagogique.

## ADV-07a — mesure cumulative bornée (NEXT)
[PREPARED] ADV-07a mesure cumulative : labs/automation/measure-cumulative-env01.py commit 6335efb5ad60309515f08b53476973d9bd72ec1b blob e24bacab8df804cf9dc0928d19260f0e7a3c1701 relu identique. ENV-01 uniquement, vérifications endpoint, 3 nodes, 10 namespaces de lab Ready, MemAvailable initial >=2GiB, Argo Synced Healthy et DB streaming async avant/après ; 4 clients logiques (2 threads dans chacun des deux Pods GitOps sur nodes distincts), POST simulé /internal/orders vers Service, P01 prix2500 x2, réponse total5000, charge bornée ~60s à max 2 req/s/client et 120 requêtes/client, aucune écriture DB ni changement manifests ; collecte /proc/meminfo et /proc/stat toutes ~2s, disque, latence médiane/p95, distribution, top final, invariance UID/restarts. Critères proposés >=100 succès par client et zéro erreur, >=1GiB disponible aux échantillons, mêmes Pods prêts et DB/Argo OK. Échantillonnage non pic absolu, pas de garantie 4 VM/4 apprenants réels ni charge saturation, pas de mesure simultanée installation. Puis sizing provisoire défendable, automatisation/replay sur VM propre, vérification navigateur Grafana et lacunes fonctionnelles pendant design demi-journées. Ne pas bloquer design par benchmark exhaustif ; aucune promesse de date, aucun changement fournisseur.
```bash
(
  set -euo pipefail
  repo="$HOME/ambient-it-kubernetes-training"
  git -C "$repo" -c core.sshCommand="ssh -i $HOME/.ssh/cloudshop_env01 -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes" fetch origin main
  script=$(mktemp)
  trap 'rm -f "$script"' EXIT
  git -C "$repo" show 6335efb5ad60309515f08b53476973d9bd72ec1b:labs/automation/measure-cumulative-env01.py > "$script"
  test "$(git hash-object "$script")" = "e24bacab8df804cf9dc0928d19260f0e7a3c1701"
  python3 "$script"
)
```
Attendu LOAD_SUMMARY, quatre clients et CUMULATIVE_LOAD_PASS. Si erreur envoyer sortie, ne pas relancer aveuglément. Pas de VM fournisseur modifiée.


## ADV-07a — résultat observé (26/11/2026)
[OBSERVED 26/11/2026] ADV-07a EXECUTED_PASS : ENV-01 2 vCPU/7.8 GiB, dix namespaces et 27 Pods lab Ready avant/après, UID/restarts inchangés. 4 clients logiques sur deux Pods GitOps, 120 succès chacun, 480/480 HTTP200 avec total5000, zéro erreur, 240 requêtes par Pod sur agents distincts, 62.028s, médiane3.2455ms, p95 6.767ms. Minimum MemAvailable3991.4MiB, swap max14.3MiB, CPU busy max échantillonné33.4% hors iowait, iowait max36.8% (premier échantillon ; cause non établie), disque libre min77.65GiB. DB cloudshop-standby streaming async avant/après, Argo Synced Healthy ; CUMULATIVE_LOAD_PASS. top final collector OTel1m/19Mi, operator2m/23Mi, Prometheus7m/124Mi, Grafana4m/105Mi, Argo controller2m/219Mi (variation vs mesure précédente), Fluentd 4 Pods 322Mi total. Échantillonnage limité ~2s ; pas saturation, pic absolu, quatre VM simultanées, installation parallèle ni restore. Charge HTTP de commandes simulées sans écriture PostgreSQL. Sizing initial désormais étayé pour charge testée, pas homologation fournisseur.

[DECISION 26/11/2026] Sur information du formateur (message Pascal, état DaaS communiqué, pas d'audit connecteur), nouvelle base proposée ENV-03 : master Ubuntu 24.04.5 LTS, KVM, 6 vCPU / 16 GB RAM / 96 GB stockage par stagiaire ; sudo et SSH déclarés OK, Docker/k3d/kubectl/Git/curl/Helm absents, DNS download.docker.com OK, HTTPS non testé. Pascal propose préparation d'une VM maître puis clones par apprenant. Ce choix remplace l'hypothèse Debian/Proxmox et anciennes tailles comme cible fournisseur, sans supprimer historique ENV-01. Nombre final, conservation VM formateur, accès nominatif, isolation, méthode clone et snapshot/restore à confirmer avec Pascal. Aucun identifiant de connexion, mot de passe, IP privée ni secret stocké. Aucun message envoyé.
[PREPARED] ENV03-00 : sur la console DaaS de la VM maître, contrôle read-only OS/architecture/CPU/RAM/disque, virtualisation, présence outils, HTTPS sortant via Python stdlib (TLS vérifié, délai borné, registry HTTP401 attendu). Si Python absent, signaler ; pas d'installation avant preuve. Puis préparer bootstrap Ubuntu 24.04 versionné, installer une seule fois outils et pack lab expurgé, précharger images si utile, tester sur master/clone pilote. Template de départ sans cluster actif, sans clés privées, kubeconfig, token, secrets, corrigés ni clone repo privé ; clones avec identités et accès propres sous contrôle Pascal. Conserver création cluster et exercices CLASS. Test restauration/reset et accès élève sur clone pilote ; pas de nettoyage destructif ni changement SSH/réseau sans accord. Reprendre conception J1-PM dès base fonctionnelle, lacunes fonctionnelles intégrées aux demi-journées, pas de répétition intégrale ENV-01.
