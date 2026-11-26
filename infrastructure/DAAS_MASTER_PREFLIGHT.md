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
