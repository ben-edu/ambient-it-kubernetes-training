# ADR-0001 — topology for the 4-person Kubernetes session

Date: 2026-11-23. Status: **PROPOSED**.

## Context
A 21-hour remote class with all official topics, repeated hands-on labs, and limited setup time. The instructor wants four independently resettable learner environments plus one teacher environment. Existing home lab VMs remain isolated from production.

## Candidate approach
- Ask Ambient IT for 4 student Linux VMs and 1 instructor Linux VM **after measuring resource needs**.
- Evaluate multi-node `k3d` inside student VM as the default educational cluster.
- Keep advanced/large observability demo on the instructor VM when shared participant resources are insufficient.
- Preserve teacher's own K3s VM and separate Argo CD VM for prototyping, not as production dependencies for learners.
- Proxmox/hypervisor request is a **fallback**, not a requirement.

## Alternatives
- A: 5 Linux VMs; test multi-node k3d.
- B: dedicated Proxmox/hypervisor with separate guest nodes.
- C: shared Kubernetes cluster with namespace per student (not preferred).

## Acceptance before status ACCEPTED
- Labs day 1–3 validated, with CPU/RAM/disk/time evidence.
- Multi-node/availability limitations correctly explained and demonstrated.
- Learner isolation/SSH and reset verified.
- Ambient IT agrees to actual allocation, access and reset rights.
- No critical dependency on personal production services.

See `RESOURCE_SIZING.md`, `LAB_OPTIONS.md` and `tests/TEST_STRATEGY.md`.
