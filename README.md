# Ambient IT — Kubernetes Training | Pilotage & Labs

> **Source of truth** for the training mission, laboratory validation, course design, and handoff. This repository is private. The ChatGPT Project is an interface for working on these files, **not** a second source of truth.

## Mission at a glance
- Training provider: **Ambient IT**; coordinator: **Matthias Maurin**, administration: **Aurélia Gooljar**.
- Format: **inter-entreprises, distanciel**, **7–9 December 2026**, 09:00–12:30 / 13:30–17:00, **21 hours**.
- Cohort: **4 participants at the last confirmed update (23 Nov 2026)**; individual positioning questionnaires pending.
- Official pedagogy: **40% theory / 60% practice**; the *entire published syllabus must be covered*. Coverage does not imply building every external component from scratch on every student VM.
- Financial reference: **€500 HT/day, €1,500 HT total**, subject to signed agreement and administrative deliverables.
- Working principle: **test first → observe → record → troubleshoot → repeat → teach**. Do not claim a lab is validated without reproduced evidence.
- Initial lab direction: **4 student environments + 1 instructor environment**, with resource sizing, network method and VM vs nested virtualisation **not yet finalized**.
- Existing isolated instructor assets: a one-node K3s lab VM; a separate Argo CD VM. Their precise connectivity must be verified before changes.
- Scope: **Kubernetes training**. Jenkins, Harbor, HAProxy, Proxmox and public DNS/TLS are **not named as mandatory teaching topics** in the official syllabus; use only when justified by a validated teaching objective.

## Start here
1. [HANDOFF.md](HANDOFF.md) — current state, blockers, next micro-step.
2. [ROADMAP.md](ROADMAP.md) — phases, gates, and what “done” means.
3. [PROJECT_RULES.md](PROJECT_RULES.md)
4. [خلاصهٔ فارسی انتقال پروژه](docs/mission/CONTEXT_FA.md) — operating discipline and security.
5. [docs/mission/SOURCE_REGISTER.md](docs/mission/SOURCE_REGISTER.md) — provenance, source locations, source-version policy.
6. [docs/requirements/SYLLABUS_COVERAGE.md](docs/requirements/SYLLABUS_COVERAGE.md) — authoritative topic-by-topic compliance checklist.
7. [docs/architecture/LAB_OPTIONS.md](docs/architecture/LAB_OPTIONS.md) — VM / k3d / nested Proxmox choices.
8. [tests/TEST_STRATEGY.md](tests/TEST_STRATEGY.md) — lab validation methodology.

## Repository map
```text
ROADMAP.md                  Phase plan and gates
HANDOFF.md                  Current truth / next action
PROJECT_RULES.md            Rules for assistants and humans
docs/mission/               Contract summaries, sources, communications
docs/requirements/          Official syllabus coverage, acceptance criteria
docs/architecture/          Inventories, topology candidates, sizing, networking
docs/decisions/             Explicit decisions and their status
infrastructure/             Read-only audits and reproducible provisioning plans
labs/day-01..03/            Actual course labs and results (not yet validated)
teaching/                   Pedagogical flow, slides, assessments, templates
tests/                      Test matrix, checklists, evidence templates
handoff/                    Minimal ChatGPT Project entrypoint
```

## Evidence and claims
Documents distinguish:
- **[SOURCE]** supported by Ambient IT official program, guide, contract or email;
- **[OBSERVED]** directly observed in command output or executed lab;
- **[PROPOSAL]** proposed design, **not** approved or tested;
- **[OPEN]** unresolved question/dependency;
- **[DECISION]** explicit recorded choice.

**Do not** silently promote a proposal to an approved requirement or a lab plan to a passing test.

## Security
No credentials, passwords, private SSH keys, kubeconfig credentials, DocuSign invitation links/codes, personal student data, bank details, raw contracts, non-public attachments or production network addresses. Use placeholders and sanitized evidence only. Even a private GitHub repository is not a secrets vault.

## Project language
- Documentation in **French for teachable technical material**; Persian explanatory notes can be included when useful.
- Shell code and Kubernetes object identifiers remain English; do not transliterate commands.
- Publish each proven exercise with an **objective, prerequisites, procedure, expected result, verification, rollback, estimated duration, and tested status**.

**State:** initial documentation scaffolding; no lab implementation or participant VM sizing has been confirmed.
