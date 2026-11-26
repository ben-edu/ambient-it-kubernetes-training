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
