# Risk register (provisional)

| ID | Risk | Impact | Mitigation / next proof |
|---|---|---|---|
| R01 | Too many official topics for 21h | superficial coverage / no time for TP | rehearsal, layered TP/demo, retain full syllabus map |
| R02 | 4 student VMs under-resourced | failures & delay | PERF-01..08 measurement |
| R03 | Student restricted network | cannot SSH/pull images | NET-01 pilot test; secured access fallback |
| R04 | No snapshot/restore | one failure blocks class | PERF-09 and documented restore |
| R05 | k3d multi-node mistaken for independent HA | misleading learning | explicitly disclose host failure domain |
| R06 | StatefulSet alone shown as DB distribution | technical error | proper replication demonstration or conceptual limitation |
| R07 | OTel/Prometheus resource spike | OOM / late finish | preinstalled charts, staged demos and measured peaks |
| R08 | Harbor/Jenkins/HAProxy production coupling | security and complex networking | avoid by default; use public test images or isolated registry |
| R09 | Incomplete participant level data | exercises too hard/easy | collect Digiforma results; bonus + beginner paths |
| R10 | Missing course/evaluation documents | administrative delay/payment | guide + contract checklist |
| R11 | Contract signed status unclear | administrative risk | verify independently, do not guess |
| R12 | Lab environment confusion | changes to wrong VM | read-only preflight, explicit target, backup approval |
