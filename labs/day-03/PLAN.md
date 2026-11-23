# LAB-03 — Jour 3 : volumes, DB, observabilité et diagnostic

**Status: NOT_TESTED**. Official mapping: J3-01..J3-12.

## Pedagogical sequencing
1. [J3-01] emptyDir vs PV/PVC, dynamic provisioning, writing a marker then recreating the Pod and verifying persistence.
2. [J3-02/03] StatefulSet and **MongoDB and/or PostgreSQL** deployed; explicitly distinguish stateful identity, PVC and **real data replication/failover**. A one-replica PostgreSQL StatefulSet is **not** a distributed DB.
3. [J3-04/06] signal models — logs, metrics, traces, monitoring, OpenTelemetry, Cloud Native observability.
4. [J3-07] Fluentd collection example and stored/readable logs.
5. [J3-08] Prometheus collects cluster/application metrics, queries demonstrate health/load.
6. [J3-09] OpenTelemetry Operator installed via version-compatible path, trace signal seen or limitation documented; may require preinstalled certificate management, inspect charts/versions first.
7. [J3-10] Grafana datasource and dashboard displaying genuine metrics.
8. [J3-11/12] View API server, controller, proxy network, and diagnose intentional failures.

## Experiments
| ID | Evidence expected | Pitfall |
|---|---|---|
| T03-A | PVC Bound, data survives Pod restart | local-path not multi-node storage HA |
| T03-B | StatefulSet has predictable identity and storage | identity ≠ DB replication |
| T03-C | DB distribution explained with tested replication or truthful guided demo | hard time limit |
| T03-D | Fluentd receives tagged application logs | noisy logs fill disk |
| T03-E | Prometheus target UP, metric query returns value | resource overhead |
| T03-F | Grafana graph shows actual sample | ingress/TLS not needed with port-forward |
| T03-G | OTel Operator and minimal tracer/collector path work | cert-manager / CRD dependencies |
| T03-H | broken app or failing Service diagnosed from log/metric/events | need reproducible incident |

## Practicality / timing
Three-day intro class cannot spend many hours installing monitoring products. Prepare verified charts/manifests and have a teacher ready-to-use environment. For each component: **short architecture → install or ready-state demo → inspect a real signal → diagnose one issue**. This must still satisfy official wording about deployment.

## Security, rollback and evidence
No production DB, TLS endpoints or real log archives. Use synthetic data and controlled load. Ensure cleanup/snapshot and record memory/storage footprint before deciding student VM RAM.

## Exit
All J3 IDs have artifacts, test evidence, measured timing and justified level of hands-on. If any test infeasible, document precise limits and an alternative demonstration; never silently delete the official topic.
