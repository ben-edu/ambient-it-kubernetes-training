# Read-only preflight: lab VMs only

**Mandatory first step before any installation.** Confirm target is isolated educational lab, NOT production. User runs commands and reports sanitized outputs. These commands make no persistent changes.

## VM-01: existing K3s lab
```bash
date -Is
hostnamectl
nproc
free -h
df -h /
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
sudo k3s --version
sudo k3s kubectl get nodes -o wide
sudo k3s kubectl get pods -A
sudo k3s kubectl get storageclass
sudo k3s kubectl get deploy,sts,ds -A
sudo k3s kubectl top nodes
sudo k3s kubectl top pods -A
```
Some commands may display private hostnames or IP addresses; **redact before committing**. Metrics-server failure is a diagnostic question, not proof the cluster is broken. Baseline output already collected for CPU/RAM/disk/K3s version, but deeper audit not completed.

## VM-02: separate VM reportedly running Argo CD
```bash
date -Is
hostnamectl
nproc
free -h
df -h /
command -v docker || true
command -v kubectl || true
command -v k3s || true
command -v helm || true
systemctl --type=service --state=running --no-pager | head -50
```
Next identify whether Argo CD is installed in a Kubernetes namespace on that VM or another method; **do not invent the answer**. Do not inspect secret values.

## Before first write/install
- User confirms VM snapshot and known restore procedure.
- User confirms exact target VM / cluster context.
- User knows whether commands edit, install, restart or delete.
- Test log has an explicit rollback plan.

## Never collect or upload
`kubectl get secrets -o yaml`, raw kubeconfig, node tokens, SSH private keys, passwords, private IPs, RIB, contract PDF and DocuSign invitation.
