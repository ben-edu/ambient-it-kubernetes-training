#!/usr/bin/env python3
"""Guest-level lab checkpoint, NOT a VM snapshot. No Docker or system cleanup."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import tempfile
from datetime import datetime, timezone

os.umask(0o077)
HOME = Path.home()
LAB = HOME / "cloudshop-lab"
BACKUP = HOME / "cloudshop-golden-checkpoint"
KNOWN_CACHE = {"argocd-v3.6.3.yaml", "cert-manager-v1.21.3.yaml",
               "opentelemetry-operator-v0.162.0.yaml", "manifests.sha256",
               "upstream-images.txt", "app-images.txt", "versions.lock.json"}
PUBLIC_HASHES = {
    "argocd-v3.6.3.yaml": "22b404352546b3bd000cd8354de793e8ca748fc8f3b2798cefe397dc4cafef27",
    "cert-manager-v1.21.3.yaml": "c04a51295adda2b1a775146751f973e787190778c7f35180861d9678876e5c74",
    "opentelemetry-operator-v0.162.0.yaml": "f3c325ea93b72f696b1682aba460b2c7bb9f8ea601b5510073c62dcb824669bb",
}

def require(ok, message):
    if not ok:
        raise SystemExit("STOP: " + message)

def run(*args):
    return subprocess.check_output(args, text=True).strip()

def exists(p):
    return p.exists() or p.is_symlink()

def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def tree(root):
    require(root.is_dir() and not root.is_symlink(), "invalid lab directory")
    result = {}
    for p in sorted(root.rglob("*")):
        mode = p.lstat().st_mode
        require(not p.is_symlink(), "symlink in lab tree")
        if stat.S_ISDIR(mode):
            continue
        require(stat.S_ISREG(mode), "non-regular file in lab tree")
        result[p.relative_to(root).as_posix()] = digest(p)
    return result

def verify_lab(root):
    files = json.loads((root / "SOURCE_BLOBS.json").read_text())
    require(len(files) == 18, "expected 18 source files")
    allow = {"README.md", "SOURCE_BLOBS.json"} | {"cache/" + n for n in KNOWN_CACHE}
    for item in files:
        p = Path(item["path"])
        require(not p.is_absolute() and ".." not in p.parts and p.parts[0] == "labs", "invalid source path")
        allow.add(p.as_posix())
        data = (root / p).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\x00" + data).hexdigest()
        require(blob == item["sha"], "source blob mismatch: " + str(p))
    hashes = tree(root)
    require(set(hashes) == allow and len(hashes) == 27, "unexpected or missing files; no backup created")
    for n, expected in PUBLIC_HASHES.items():
        require(hashes["cache/" + n] == expected, "public manifest mismatch: " + n)
    lock = json.loads((root / "cache/versions.lock.json").read_text())
    require(len(lock) == 19, "expected 19 image lock entries")
    for item in lock:
        info = json.loads(run("docker", "image", "inspect", item["ref"]))[0]
        require(info["Id"] == item["id"] and info["Architecture"] == "amd64", "locked image mismatch: " + item["ref"])
    return hashes

def guard():
    os_release = Path("/etc/os-release").read_text().splitlines()
    require("ID=ubuntu" in os_release and 'VERSION_ID="24.04"' in os_release, "Ubuntu 24.04 only")
    require(run("dpkg", "--print-architecture") == "amd64", "amd64 required")
    require(run("systemd-detect-virt") == "kvm", "KVM required")
    require(int(run("nproc")) >= 6 and os.getuid() != 0, "wrong VM or root session")
    require(not os.environ.get("DOCKER_HOST") and not os.environ.get("DOCKER_CONTEXT"), "external Docker override")
    context = run("docker", "context", "show")
    require(run("docker", "context", "inspect", context, "--format", "{{.Endpoints.docker.Host}}") == "unix:///var/run/docker.sock", "local Docker only")
    require(run("docker", "version", "--format", "{{.Server.Version}}") == "29.10.0", "Docker version differs")

def clean():
    require(not run("k3d", "cluster", "list", "--no-headers"), "cluster exists; use approved targeted class reset first")
    require(not run("docker", "ps", "-aq"), "containers exist; no automatic removal")
    require(not run("docker", "volume", "ls", "-q"), "volumes exist; no automatic removal")
    require(not exists(HOME / ".cloudshop-daas-smoke-kubeconfig"), "smoke kubeconfig exists")

def inventory():
    return {
        "packages": sorted(run("dpkg-query", "-W", "-f=${Package}\t${Architecture}\t${Version}\n").splitlines()),
        "images": sorted(set(run("docker", "image", "ls", "-a", "--no-trunc", "--digests", "--format", "{{.Repository}}:{{.Tag}}|{{.Digest}}|{{.ID}}").splitlines())),
        "networks": sorted(run("docker", "network", "ls", "--format", "{{.Name}}|{{.Driver}}|{{.Scope}}").splitlines()),
        "tools": {name: digest(Path(shutil.which(name))) for name in ("docker", "k3d", "kubectl", "git", "python3")},
    }

def load_backup():
    require(BACKUP.is_dir() and not BACKUP.is_symlink(), "checkpoint missing")
    meta = BACKUP / "baseline.json"
    require(meta.is_file() and not meta.is_symlink(), "baseline missing")
    data = json.loads(meta.read_text())
    require(data["schema"] == 1 and tree(BACKUP / "lab") == data["lab"], "backup files differ from recorded hashes")
    return data

def compare(data):
    current = inventory()
    drift = [name for name in current if current[name] != data["inventory"][name]]
    if tree(LAB) != data["lab"]:
        drift.append("lab files")
    for name in drift:
        print("DRIFT:", name)
    require(not drift, "baseline differs; review before any handoff")
    verify_lab(LAB)
    print("DAAS_LAB_BASELINE_MATCH")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["capture", "check", "restore-lab"])
    args = parser.parse_args()
    guard()
    clean()
    if args.action == "capture":
        require(not exists(BACKUP), "checkpoint exists; no overwrite")
        hashes = verify_lab(LAB)
        baseline = {"schema": 1, "created_utc": datetime.now(timezone.utc).isoformat(),
                    "lab": hashes, "inventory": inventory()}
        staging = Path(tempfile.mkdtemp(prefix=".cloudshop-checkpoint-", dir=HOME))
        try:
            shutil.copytree(LAB, staging / "lab")
            require(tree(staging / "lab") == hashes, "copy verification failed")
            (staging / "baseline.json").write_text(json.dumps(baseline, indent=2) + "\n")
            require(not exists(BACKUP), "checkpoint appeared; no overwrite")
            staging.rename(BACKUP)
        finally:
            if staging.exists():
                shutil.rmtree(staging)
        print("LAB_FILES_VERIFIED=18")
        print("IMAGES_VERIFIED=19")
        print("DAAS_LAB_CHECKPOINT_CAPTURED")
        print("CHECKPOINT_PATH=" + str(BACKUP))
    elif args.action == "check":
        compare(load_backup())
    else:
        data = load_backup()
        require(not LAB.is_symlink(), "lab path is a symlink")
        verify_lab(BACKUP / "lab")
        staging = Path(tempfile.mkdtemp(prefix=".cloudshop-restore-", dir=HOME))
        previous = HOME / ("cloudshop-lab-before-restore-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
        moved = False
        try:
            shutil.copytree(BACKUP / "lab", staging / "lab")
            require(tree(staging / "lab") == data["lab"], "restore copy mismatch")
            if exists(LAB):
                require(LAB.is_dir() and not exists(previous), "cannot safely preserve current lab")
                LAB.rename(previous)
                moved = True
            try:
                (staging / "lab").rename(LAB)
            except BaseException:
                if moved and not exists(LAB):
                    previous.rename(LAB)
                raise
        finally:
            if staging.exists():
                shutil.rmtree(staging)
        if moved:
            print("PREVIOUS_LAB_PRESERVED=" + str(previous))
        print("DAAS_LAB_FILES_RESTORED")
        compare(data)

if __name__ == "__main__":
    main()
