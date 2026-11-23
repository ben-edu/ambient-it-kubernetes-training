# LAB-02 — Jour 2 : objets, releases, GitOps et gestion des logs

**Status: NOT_TESTED**. Official mapping: J2-01..J2-17.

## Prerequisites
Passing LAB-01, disposable cluster, public sample image, working Git repository for demo, isolated login credentials, stable network.
No privileged integration with production Git, Jenkins, Harbor or HAProxy.

## Proposed learning path
1. [J2-01/06] Pods, kubectl describe/logs/exec, Labels/selectors, ConfigMap and Secret (fake credential); comparison of ClusterIP/NodePort/LoadBalancer/Headless; service exposure.
2. [J2-07/11] Job, ReplicaSet, DaemonSet (multi-node needed to show one Pod/node), YAML deployment, replicas and scaling.
3. [J2-12] Install/discuss a distributed log manager. The official day 2 does **not specify a product**; select one compatible with day 3 Fluentd and document choice. Avoid duplicate full logging stacks if not necessary.
4. [J2-13/16] Deployment updates, rolling update and rollback; blue/green and canary with observable version distribution (not mere slides).
5. [J2-17] GitOps: commit manifest change, Argo CD notices/syncs, Kubernetes reaches desired state.

## Experimental checkpoints
| ID | Pass criterion | Notes |
|---|---|---|
| T02-A | Correct ConfigMap/Secret references and Pod data visible safely | Never print live secret |
| T02-B | Four Service types explained; ClusterIP/NodePort working, LoadBalancer/Headless limitations shown | K3s Traefik/ServiceLB behavior |
| T02-C | Replicas + DaemonSet correctly scheduled | Requires multi-node logical cluster |
| T02-D | Job Completes, verified exit | set TTL only if planned |
| T02-E | centralized logs retrievable | choose logger/log backend first |
| T02-F | new app version rolls out and old version can be restored | record timing |
| T02-G | blue/green/canary traffic routing demonstrated truthfully | select simplest scheme |
| T02-H | Git commit → Argo CD sync → live app updated | distinguish CI and CD |

## Resource concerns
Argo CD already exists in one cluster and a separate VM is reported; determine location before reusing. It may be simpler to install isolated Argo CD for student exercise, but benchmark memory. Use prepared manifests, not 4 students configuring complex OAuth/SSO.

## Deliverables and exit
Learner lab sheet, instructor answers, Git template with only non-secret manifests, troubleshooting map and reset path. All J2 source IDs covered; no test marked pass until run.
