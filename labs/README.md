# Laboratory design — not yet executed

Official syllabus coverage: `docs/requirements/SYLLABUS_COVERAGE.md`.
Plans: `day-01/PLAN.md`, `day-02/PLAN.md`, `day-03/PLAN.md`.

## Fundamental principle
A lab becomes teachable only once the instructor performs it from a documented baseline, measures duration and resources, provides a successful expected result, and confirms rollback.

## Proposed fil rouge
A small, licence-compatible sample HTTP app:
1. Docker image and first container.
2. Deploy to K3s/k3d, expose and scale.
3. ConfigMap, Secret with dummy values, Service and deployment update.
4. Store configs in Git and sync via Argo CD.
5. Add persistence/DB when justified.
6. Observe metrics, logs and traces; diagnose an injected failure.

**No project code or sample image chosen yet.** Do not suggest an already-existing application has been tested.

## Each lab must include
Objective, syllabus IDs, learner prerequisites, VM assumptions, theoretical mini-brief, commands/actions, expected output, troubleshooting, reset, duration and instructor correction. Use `teaching/exercises/EXERCISE_TEMPLATE.md`.

## No premature commitments
Proxmox is an option, not a contractual prerequisite; Jenkins, Harbor, HAProxy are supplemental and not required by the official 3-day syllabus.
