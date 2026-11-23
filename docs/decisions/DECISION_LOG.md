# Decision log — keep decisions separate from suggestions

| ID | Date | Status | Decision / question |
|---|---|---|---|
| D01 | 2026-11-23 | DECIDED | GitHub private repository is the working source of truth; the ChatGPT Project refers to it. |
| D02 | 2026-11-23 | DECIDED | Follow official syllabus fully; each item gets evidence and a pedagogical treatment. |
| D03 | 2026-11-23 | DECIDED | Prototype every core lab before slides/VM specifications; test output is evidence. |
| D04 | 2026-11-23 | DECIDED | Keep training/test separate from production. |
| D05 | 2026-11-23 | PROPOSED | Four independent student VMs plus one instructor VM; allocation not requested finally. |
| D06 | 2026-11-23 | OPEN | k3d multi-node vs separate VM nodes vs Proxmox hypervisor. |
| D07 | 2026-11-23 | OPEN | Actual CPU/RAM/disk required, SSH paths, backup/snapshot/recovery. |
| D08 | 2026-11-23 | OPEN | DocuSign signature completion not verified. |
| D09 | 2026-11-23 | OPEN | Student questionnaires still pending at latest update. |
| D10 | 2026-11-23 | DECIDED | Harbor, Jenkins, HAProxy, public DNS/TLS not mandatory in this Kubernetes course. |
| D11 | 2026-11-23 | OPEN | Exact topology/role of distinct Argo CD VM. |

For structural decisions, write an ADR with context, alternatives, implications, acceptance and supporting test result. Never close OPEN based on guesses.

D12 — 2026-11-24 — DECIDED — [ADR-0002](ADR-0002-pedagogical-strategy.md) : CloudShop, unité demi-journée, introduction théorique puis TP Docker intégré, six ressources obligatoires, design system et contrôle qualité. Remplace les choix pédagogiques antérieurs incompatibles ; D03 s'applique aux supports finaux, pas à la scénarisation itérative.
