# LAB-01 — Jour 1 : conteneurs, création du cluster, app et scale

**Status: NOT_TESTED.** Exact commands will only be finalized after preflight and a safe snapshot. Source official: J1-01..J1-15.

## Learning path
1. [J1-01/03] Explain monolith/microservices and 12-factor using the eventual sample HTTP app.
2. [J1-04/08] Docker vs containerd, pull/run/inspect/logs/exec container, Dockerfile and custom image; public vs private registry.
3. [J1-09] Create a **disposable lab cluster** using K3s/k3d, compare local/datacenter/cloud paths conceptually.
4. [J1-10/11] Diagram control plane vs node; map kubectl command to API and reconciliation.
5. [J1-12] Demonstrate workload scheduling across **multiple nodes**, not merely 3 replicas on one.
6. [J1-13/15] Deploy sample app, inspect Pod, Service, logs, port-forward/HTTP response, scale replicas.

## Proposed experiments BEFORE classroom
| ID | Experiment | Pass evidence | Risks |
|---|---|---|---|
| T01-A | Docker installed/working on disposable VM | version/info minus secrets; sample container response | registry network |
| T01-B | Build/pull custom image | tag and run app in Docker | BuildKit dependencies |
| T01-C | Create k3d 1server + 2agents | 3 Ready nodes | RAM, CPU, nested Docker network |
| T01-D | kubectl declarative deploy | desired Pods Ready | image registry |
| T01-E | expose service safely | curl working through tunnel/port-forward | corporate firewall |
| T01-F | scale replicas to 3 | target replicas and scheduling observed | node capacity |
| T01-G | break an app Pod intentionally in isolated lab | controller recovers app, explain scope | do not simulate production HA |

## Required inputs
Clean VM template, access sudo, Docker, k3d candidate version, kubectl, public registry reachable, Git source of sample app; no real credentials or personal Harbor.

## Expected pedagogical artifacts
- One topology diagram, one interactive architecture explanation, a learner command sheet with expected outputs, and instructor correction with common failure modes.
- Coverage of **all J1 IDs**, including « 12 factors » and public/private repositories.
- Timing: **to measure**; make a first TP in roughly first hour as suggested in trainer guide.

## Exit gate
No claims of completion until every required T01 test has a result log and a repeat from clean state. Include cleanup/rebuild procedure before classroom use.
