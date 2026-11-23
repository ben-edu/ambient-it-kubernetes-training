# Test-first training preparation

## Why
The official 3-day syllabus is unusually dense. Test each lab on an isolated environment, measure its duration and resource use, use the real result as basis of slides and learner exercises, then request adequate VM capacity from Matthias.

## Single experiment loop
1. Choose one syllabus ID and one measurable learning objective.
2. Capture starting state, versions, CPU/RAM/disk and snapshot ID (no secrets).
3. State expected result and rollback.
4. Run one precise command or action on a confirmed lab VM.
5. Observe actual behavior and performance; preserve sanitized evidence.
6. Mark EXECUTED_PASS, EXECUTED_FAIL or BLOCKED.
7. Diagnose and repeat if necessary; do not mark success just from a plausible command.
8. Convert verified execution into learner handout, instructor correction and slides.
9. Update `HANDOFF.md`, `ROADMAP.md`, syllabus coverage, and test log.

## Trial list
| ID | Goal | Evidence |
|---|---|---|
| PERF-01 | idle Linux + K3s/k3d footprint | resources and versions |
| PERF-02 | 3 replicas, Service and network connectivity | working curl and scheduling |
| PERF-03 | create/reset 1 server + 2 agent k3d | topology, timing, overhead |
| PERF-04 | Git push → Argo CD sync → Pod rollout | app sync and desired version |
| PERF-05 | PVC + DB + restart | persistence and caveats |
| PERF-06 | Fluentd collect app logs | retrievable logs |
| PERF-07 | Prometheus + Grafana + OTel footprint | dashboard data and metrics |
| PERF-08 | four student workloads simultaneously | peak RAM/CPU, latency, network |
| PERF-09 | snapshot restore and rejoin | measured recovery time |
| NET-01 | student access path | secure SSH, DNS, HTTPS, local UI |

## Safety gate
Never run heavy monitoring installation against existing 2-vCPU lab before confirming available resources and rollback. Production network and secrets are out-of-scope. No external direct SSH/Kubernetes API access without secure access design.

## Pedagogical gate
All official rows in `docs/requirements/SYLLABUS_COVERAGE.md` must be traceable to an activity, teacher notes, expected outputs and supported teaching method. In particular, do not call a single-host node restart proof of infrastructure HA; nor a single StatefulSet proof of a replicated database.
