# ENV03-00 — DaaS master preflight (read-only)
[PREPARED 26/11/2026] Run only in the Ubuntu master DaaS console, not ENV-01. No sudo, packages, credentials, private IPs, or cluster changes. Python 3 standard library uses verified HTTPS, HTTP 401 expected on unauthenticated registry endpoints. This verifies endpoints only, not registry auth/token/CDN paths or actual image pulls. If Python missing or a target fails, report and diagnose; no install yet. Compare architecture and actual RAM/disk with proposed allocation. No output from identity/network commands needed.

```bash
(
  set -e
  echo '=== SYSTEM ==='
  grep -E '^(PRETTY_NAME|VERSION_ID)=' /etc/os-release
  uname -m
  nproc
  free -h
  df -h /
  systemd-detect-virt || true
  echo '=== TOOLS ==='
  for c in docker k3d kubectl git curl helm python3; do
    if command -v "$c" >/dev/null 2>&1; then
      printf '%s: present\n' "$c"
    else
      printf '%s: absent\n' "$c"
    fi
  done
  echo '=== HTTPS EGRESS ==='
  python3 - <<'PY'
import urllib.request
from urllib.error import HTTPError

targets = [
    ("Docker APT Ubuntu", "https://download.docker.com/linux/ubuntu/dists/noble/InRelease", {200}),
    ("GitHub public Git", "https://github.com/ben-edu/cloudshop-gitops-lab.git/info/refs?service=git-upload-pack", {200}),
    ("Docker Hub registry", "https://registry-1.docker.io/v2/", {200, 401}),
    ("GitHub Container Registry", "https://ghcr.io/v2/", {200, 401}),
    ("Kubernetes download", "https://dl.k8s.io/release/stable.txt", {200}),
    ("Ubuntu archive", "https://archive.ubuntu.com/ubuntu/dists/noble/InRelease", {200}),
]
ok = True
for name, url, expected in targets:
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            status = response.status
    except HTTPError as exc:
        status = exc.code
    except Exception as exc:
        print(f"{name}: FAIL ({type(exc).__name__})")
        ok = False
        continue
    good = status in expected
    print(f"{name}: HTTP {status} {'OK' if good else 'FAIL'}")
    ok = ok and good
print("DAAS_HTTPS_PREFLIGHT_PASS" if ok else "DAAS_HTTPS_PREFLIGHT_INCOMPLETE")
PY
)
```

Expected DAAS_HTTPS_PREFLIGHT_PASS plus inventory. Then Ubuntu bootstrap with pinned tools; master starting point before student exercises. See [ADR](../docs/decisions/ADR-DAAS-2026-11-26.md).


[OBSERVED 26/11/2026] ENV03-00 EXECUTED_PASS : Ubuntu 24.04.5 LTS x86_64 KVM, 6 vCPU, RAM 15Gi affichés/14Gi disponibles, swap4Gi non utilisé, racine95G/14G utilisés/78G libres. Docker/k3d/kubectl/Git/curl/Helm absents, Python3 présent. HTTPS Docker APT, GitHub public, Kubernetes download, Ubuntu archive HTTP200 ; Docker Hub et GHCR HTTP401 attendu. DAAS_HTTPS_PREFLIGHT_PASS. Aucun secret, hostname ou IP enregistré. Pull réel et sudo à vérifier à l'exécution.
[PREPARED] ENV03-01 : infrastructure/scripts/bootstrap-ubuntu24-daas.sh commit ca07b502dda38a9bc9bc710421b35cd21240d748 blob d44501a4087e051fe1eb6554ecde08ee66267a4f, relu après délai de cohérence. Copie du script dans console DaaS sans clone privé ni credential. Ubuntu24.04 amd64/KVM garde, refus outils/paquets Docker existants et dépôt/keyring existants, apt sans suppressions ni upgrade global, Docker CE/CLI 29.10.0 version Ubuntu noble, containerd/buildx/compose dépendances résolues et relevées, k3d v5.9.0 et kubectl v1.36.6 téléchargés des releases officielles avec SHA256, groupe docker ajouté uniquement au compte lab déjà sudo (équivalent root, reconnexion nécessaire), test réel hello-world, aucun cluster. Si erreur arrêt et diagnostic, pas de relance aveugle. Sources https://docs.docker.com/engine/install/ubuntu/ ; https://github.com/k3d-io/k3d/releases/tag/v5.9.0 ; https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/. Aucun Helm, aucun secret/clé privée, aucun changement SSH/réseau fournisseur. Ensuite pack lab expurgé et cache images, test cluster temporaire puis état de départ propre avant clone.


[OBSERVED 26/11/2026] ENV03-01 PARTIAL : bootstrap stopped at k3d checksum pipeline; see HANDOFF. Docker apt installation and service start commands preceded the failure; do not rerun the guarded full bootstrap. k3d/kubectl and Docker group validation remain pending.
[CORRECTION] Bootstrap checksum handling now uses GitHub release asset digest API with CRLF-safe fallback. Targeted recovery: [recover-ubuntu24-daas-tools.sh](scripts/recover-ubuntu24-daas-tools.sh). Run only after reading its guards; it checks Docker 29.10.0/service before installing k3d v5.9.0 and kubectl v1.36.6. No cluster is created.


[CORRECTION 26/11/2026] Le dépôt canonique est privé : le curl raw non authentifié proposé précédemment est invalide. Ne pas déposer de clé/token sur Golden VM. Copier le script depuis la page GitHub authentifiée (commit ae5d50823aaf868602b03aca10580bd01ecaf7ff, blob 2301c94330bfe15ee998038caacafd065949fdca, relu exact), l'exécuter localement sur Ubuntu DaaS. Fallback digest si API inaccessible, parsing CRLF et astérisque, deux checksums avant installation. Le problème initial n'établit aucune incompatibilité Ubuntu/Debian. [PROPOSAL] Conserver Ubuntu 24.04, réutiliser manifests/images et vérifier portabilité par smoke test + reset; budget d'exécution indicatif 30–70 min pour master après disponibilité du pack, hors préparation du pack, problèmes nouveaux, clone fournisseur et conception pédagogique; pas une durée mesurée ni garantie. Pas de réinstallation de Docker ou de répétition exhaustive ENV-01.


[OBSERVED 26/11/2026] ENV03-01 EXECUTED_PASS (recovery ciblé sur la VM maître DaaS) : DOCKER_SERVER=29.10.0 ; paquets containerd.io 2.4.2-4~ubuntu.24.04~noble, docker-buildx-plugin 0.39.1-1~ubuntu.24.04~noble, docker-compose-plugin 5.8.0-1~ubuntu.24.04~noble, docker-ce/cli 5:29.10.0-1~ubuntu.24.04~noble. k3d v5.9.0 (version K3s par défaut annoncée v1.35.5-k3s1), kubectl client v1.36.6 / Kustomize v5.8.1, Git 2.43.0. SHA256 k3d et kubectl : « Réussi ». `sudo docker run --rm hello-world` a tiré l'image amd64 et exécuté le conteneur (« Hello from Docker! »). `sudo k3d cluster list` ne montre aucune entrée (seulement l'en-tête) : aucun cluster créé. RAM 15Gi total / 14Gi disponibles ; swap 4Gi / 0 utilisé ; racine 95G / 14G utilisés / 77G disponibles (16%). `sudo usermod -aG docker ambient-user` exécuté par recovery, mais `id -nG` dans la session courante n'affiche pas encore docker : groupe effectif dans une nouvelle session et test Docker sans sudo restent À VÉRIFIER. Helm non installé/non vérifié dans ce recovery. Aucun secret, clé, hostname ou IP consigné. La preuve ENV03-01 confirme l'installation de base, pas encore la préparation du pack CloudShop, le cluster temporaire, le reset, les clones ou l'accès stagiaire.
[NEXT unique] Vérifier l'adhésion persistante de ambient-user au groupe docker après reconnexion DaaS : `getent group docker`, `id -nG`, puis `docker run --rm hello-world` sans sudo ; si la session courante ne reflète pas le groupe, se déconnecter/reconnecter avant le test. Ensuite ENV03-02 : préparer le pack pédagogique CloudShop expurgé depuis les artefacts canoniques GitHub et planifier l'import/cache des images ; ne pas cloner le dépôt privé sur le Golden VM, ne pas créer de cluster permanent, ne pas supprimer ni nettoyer d'éléments sans protocole.


[OBSERVED 26/11/2026] ENV03-01b : getent group docker retourne docker:x:984:ambient-user (adhésion persistante confirmée). id -nG session actuelle ne contient pas docker ; docker run --rm hello-world sans sudo échoue permission denied sur unix:///var/run/docker.sock. Installation et groupe persistants OK ; activation dans session effective non validée. Ne pas chmod/chown socket, ne pas réinstaller Docker.
[PREPARED] Exécuter newgrp docker dans le terminal DaaS actuel, puis id -nG, docker run --rm hello-world et k3d cluster list sans sudo. Nouvelle session utilisateur requise si newgrp échoue ; pas de reboot ni changement de permissions. Attendre preuve accès sans sudo avant ENV03-02.


[OBSERVED 26/11/2026] ENV03-01b EXECUTED_PASS : newgrp docker, id -nG affiche docker, docker run --rm hello-world sans sudo réussi, k3d cluster list sans sudo affiche seulement en-tête. Installation base complète ; groupe persistant confirmé auparavant par getent. Nouvelle session utilisateur après clonage devra reprendre groupe docker. Aucun cluster.
[PREPARED] ENV03-02 lot initial : infrastructure/scripts/install-daas-lab-initial.py commit 2f5885dae82c146094327848851f79655718f9a0 blob 96b4db789443c68b8e37ecdb4fc0e4bb155b9182, relu. 18 fichiers allowlist (3 Dockerfiles, 6 fichiers app, 9 manifests), contenus exacts et SHA Git contrôlés avant et après écriture ; README et SOURCE_BLOBS.json générés. Aucun dépôt privé, clé, token, correction, script spécifique ENV-01. SecretKeyRef uniquement, secrets générés pendant TP. Destination ~/cloudshop-lab nouvelle uniquement ; refus écrasement, staging et nettoyage ciblé en cas d'erreur ; aucun déploiement/installation réseau. Transférer depuis page GitHub authentifiée par copie dans nano ou téléchargement local puis upload si DaaS le permet, jamais curl raw privé non authentifié ni clé/token dans VM. Exécuter python3 ~/install-daas-lab-initial.py, attendre LAB_FILES_VERIFIED=18 et DAAS_LAB_INITIAL_PACK_PASS. Lot technique initial, pas pack final : bootstrap GitOps HTTPS, versions.lock, procédures CLASS/reset, images et vérifications restent à compléter. Ne pas appliquer tous manifests ensemble (CIDR/noms nodes/namespace/secrets à vérifier). Ensuite ENV03-03 cache/build ciblés, ENV03-04 smoke test/reset, reprise conception J1-PM.


[OBSERVED 26/11/2026] ENV03-02 EXECUTED_PASS : exécution python3 install-daas-lab-initial.py sur VM maître Ubuntu DaaS, LAB_FILES_VERIFIED=18, LAB_PATH=/home/ambient-user/cloudshop-lab, DAAS_LAB_INITIAL_PACK_PASS. Aucun cluster ni déploiement créé par cet installateur. Pack technique initial transféré, pas pack final.
[PREPARED] ENV03-03 : infrastructure/scripts/cache-daas-lab-images.sh commit ad8745a9412f34858bbc93995ec8200edc73d652 blob 1152507b739bbde28e98c6464662ccb2d38f6055 relu identique. Garde Ubuntu24.04 amd64, Docker29.10.0, aucun conteneur ni cluster, 18 blobs sources vérifiés, 4GiB RAM disponibles/20GiB disque minimum, refus cache ou tags app existants. Télécharge manifests officiels ArgoCD3.6.3, cert-manager1.21.3 et OTel Operator0.162.0 vers ~/cloudshop-lab/cache, valide SHA256 cert-manager/OTel observés ENV-01, relève hash Argo (pas référence ENV-01 connue). Extrait les clés image explicites (pas inventaire exhaustif dynamique), ajoute base Python épinglée, K3s v1.35.5-k3s1, registry:3, PostgreSQL17.12-bookworm, pulls séquentiels linux/amd64, construit quatre images CloudShop (monolith1.0, catalogue1.0, commandes1.0 et1.1) depuis Dockerfiles existants. Enregistre IDs/digests/arch dans cache/versions.lock.json, fichiers manifests et liste refs, bilan disque. Cache Docker hôte seulement, pas cache containerd des nodes ; import local à préparer et vérifier au TP ou smoke test (méthode ctr amd64 déjà validée ENV-01). Les images système K3s et auxiliaires k3d peuvent encore nécessiter Internet. Tags upstream non immuables sauf digest Python, digest réel relevé après pull, pas de garantie offline ni clonage cache fournisseur. Aucun secret, aucun cluster/containeur lancé par protocole (build Docker utilise workers temporaires). Transférer script depuis page GitHub authentifiée, exécuter bash ~/cache-daas-lab-images.sh sans sudo (newgrp actif). Attendre DAAS_IMAGE_CACHE_PASS et IMAGES_VERIFIED ; si erreur ne pas rejouer le bloc ni supprimer cache, fournir sortie pour reprise ciblée. Ensuite ENV03-04 smoke test + reset, pas de répétition exhaustive.


[OBSERVED 26/11/2026] ENV03-03 première tentative : bash ~/cache-daas-lab-images.sh échoue permission denied sur socket Docker. Groupe docker persistant et accès sans sudo via newgrp validés précédemment ; hypothèse session actuelle sans groupe effectif, non vérifiée à cette tentative. Le script s'arrête au contrôle Docker initial, avant mkdir cache, téléchargement ou build ; aucune répétition d'installation nécessaire. [NEXT] Exécuter `sg docker -c 'bash "$HOME/cache-daas-lab-images.sh"'` dans ENV-03. Si échec, diagnostic id -nG, getent group docker, stat socket et docker version dans sg ; ne pas modifier permissions ni utiliser sudo pour tout le script.


[OBSERVED 26/11/2026] ENV03-03 PARTIAL : sg docker fonctionne ; LAB_SOURCE_VERIFIED=18. Trois manifests publics téléchargés et SHA256 relevés : ArgoCD 22b404352546b3bd000cd8354de793e8ca748fc8f3b2798cefe397dc4cafef27, cert-manager c04a51295adda2b1a775146751f973e787190778c7f35180861d9678876e5c74, OTel operator f3c325ea93b72f696b1682aba460b2c7bb9f8ea601b5510073c62dcb824669bb. Deux derniers correspondent à ENV-01. Arrêt à 'Unrecognized image in opentelemetry-operator-v0.162.0.yaml:' (valeur vide), extraction par regex confond vraisemblablement image: de schéma CRD et image runtime ; cause précise de la ligne à confirmer par parseur. Aucun pull/build lancé, cache/manifestes conservés.
[CORRECTION/PREPARED] cache-daas-lab-images.sh révisé commit 9f33c10d97b91c4d19390859cbf776e97e835491 blob 65351b661f1d35faaa9ac13c971cc51f7bce7208, relu identique. Mode --resume-manifests utilise cache existant sans redownload, vérifie les trois SHA256 observés et sources ; parsing PyYAML safe_load_all ciblé sur PodSpec des workloads et spec.image du CR OpenTelemetryCollector, ignore schémas CRD ; si module absent installe seulement python3-yaml via sudo apt-get install --no-remove. Écrit liste tmp puis rename, pulls/build ensuite comme avant. Pas de cache supprimé, pas de cluster ni de modification Docker permissions. Copier version révisée depuis GitHub authentifié vers ~/cache-daas-lab-images-v2.sh, puis `sg docker -c 'bash "$HOME/cache-daas-lab-images-v2.sh" --resume-manifests'`. Attendre DAAS_IMAGE_CACHE_PASS. Non exécuté ; en cas d'erreur fournir sortie et ne pas recommencer à l'aveugle. Extraction couvre références explicites, pas images dynamiques.


[OBSERVED 26/11/2026] ENV03-03 EXECUTED_PASS après correction parsing YAML : DAAS_IMAGE_CACHE_PASS, IMAGES_VERIFIED=19 (15 upstream + 4 builds CloudShop amd64). Cache Docker hôte : 20 images au total incluant hello-world, 4.857GB, 0 conteneur, 0 volume, build cache185.4MB. RAM15Gi total/1.7Gi used/13Gi available, swap4Gi/0 utilisé, disque95G/19G used/72G avail. Dernier build commandes1.1 0.707s. IDs CloudShop monolith1.0 sha256:847790c0867d2da9526e7bd650dbc06a59dec39e65b5036222534d20d8b7f7b3, catalogue1.0 sha256:d95a2840a1eac52ece461f4e04cb559eb8a290db24af5aefc841a2c3f3ef8f46, commandes1.0 sha256:1e9f53a1b8bcdfab907f05716e0faef564ff1074527d489826b6caabd115d699, commandes1.1 sha256:f7af91bc574692734a6c4c03867339f2839485d6c4ac8b4c052ade8aeb025569. IDs PostgreSQL/Fluentd/Prometheus/Grafana concordent ENV-01 ; versions.lock.json local produit, digest repo non communiqué dans sortie (ne pas inventer). Aucun cluster/volume, pas de preuve exécution applicative ni import node store Ubuntu.
[PREPARED] ENV03-04a smoke-daas-ubuntu24.sh commit d7f5abfdb737cfc12c2fd11a8f2149f85f47095e blob 6e777e0c6c6ad541fb91ae839aca079204d1fdf2 relu identique, non exécuté. Exécuter uniquement sur DaaS Ubuntu master via sg docker ; garde OS/KVM/6CPU/Docker29.10.0, aucun conteneur/cluster, port16443 libre, kubeconfig dédié absent, RAM>=6GiB et disque>=30GiB, vérifie blobs/lock IDs/arch et manifests. Archive unique docker image save --platform linux/amd64 de 15 images runtime puis import ctr sur 3 nodes (méthode groupée non testée, ENV-01 import unitaire validé). Création temporaire cloudshop-k8s 1 server/2 agents, API loopback, kubeconfig privé dédié, pas de changement kubeconfig par défaut. CloudShop HTTP products/commande 5000 ; PostgreSQL PVC et replication streaming async (CIDR standby adapté dans copie temporaire, secrets aléatoires locaux) ; ArgoCD public HTTPS à révision pin fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241 relue, 2 replicas, Synced Healthy, pas de modification repo/SSH partagé ; Fluentd DS3 et receiver Ready (collecte non retestée), Prometheus 3 targets UP et Grafana health, cert-manager webhook et OTel CR/ownerReference Ready (pas de trace retestée). Pas de charge saturation, navigateur, preuve failover, trace interservices, replay intégral ou accès clone. Garde cluster et kubeconfig local après PASS/échec pour diagnostic, archive et secrets temporaires effacés seulement ; reset ciblé distinct après preuves, ne pas cloner en l'état. Si échec fournir sortie sans relance/cleanup. Ensuite ENV03-04b reset du seul cluster temporaire, vérification cache conservé, aucun secret/cluster dans template, coordination Pascal et suite conception. Aucun temps garanti.


[OBSERVED 26/11/2026] ENV03-04a PARTIAL : script atteint CloudShop après import groupé des 15 images runtime sur les trois nodes (progression et dernière durée 30.676s, sorties précédentes tronquées ; commandes précédentes ont franchi set -e). CoreDNS/local-path-provisioner rollout OK. Namespace cloudshop, Deployments/Services catalogue et commandes créés ; deux rollouts OK. Première requête GET /api/products depuis pod catalogue vers FQDN Service catalogue échoue ConnectionRefusedError errno111, URLError, exit1. Aucun POST métier ni étape PostgreSQL/Argo/observabilité exécutée. Cause exacte non établie (propagation Service/endpoints ou réseau/proxy possibles), ne pas conclure incompatibilité Ubuntu. Ne pas recréer/importer/effacer cluster.
[PREPARED] Reprise ciblée infrastructure/scripts/resume-daas-smoke-after-http.sh commit 7ff1edb81dfd111e162f9fd2e6fe3b17fe4b4a00 blob 9d9da5a2afd0f79713c177b4c64e721dfa2acf8a, relu identique. Garde Ubuntu24.04/KVM/6CPU, daemon local, cluster cloudshop-k8s seul, kubeconfig dédié endpoint loopback, 3 nodes Ready, namespaces avancés absents et hashes manifests. Inspection endpointslices, vérification health local/commandes, GET catalogue et POST commande simulée (5000, v1.0), bypass proxy HTTP interne et jusqu'à 12 tentatives bornées pour erreurs transport/HTTP ; si échec logs/diagnostic DNS+health, arrêt avant création namespace avancé. Si PASS reprend exactement tail PostgreSQL, Argo HTTPS, Fluentd, Prometheus/Grafana, cert-manager/OTel du smoke initial, conserve cluster. Aucune réimportation ni recréation, pas de modification réseau. Transférer via page GitHub authentifiée, exécuter sg docker -c 'bash "$HOME/resume-daas-smoke-after-http.sh"'. Attendre preuves PASS ou échec ; pas de cleanup ni relance aveugle.
