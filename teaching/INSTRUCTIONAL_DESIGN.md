# Instructional design — continuous theory + practice

Source: Ambient IT course sheet 08/09/2026 + trainer guide 20/05/2025; 40 % theory / 60 % practical, 21h total.

## Teaching policy
- One progressive **fil rouge**, not dozens of disconnected Hello World examples.
- Short concept explanation → live instructor demo → student action → observable result → correction + common errors.
- Adapt pace based on first lab and Digiforma positioning. Advanced students get bonus labs; beginners get guided steps.
- Always cover full inter-company syllabus, even where advanced modules are offered as guided demonstrations instead of full independent builds.
- Trainer's existing two VMs are prototyping assets, not evidence that student infrastructure is ready.

## Time budget
21h instructor-led (3×7h):
- **Theory target**: 8h24 (40%).
- **Hands-on target**: 12h36 (60%), including actual terminal practice and problem-solving.
- Deliberately alternate short cycles (e.g. 15 min concepts + 30 min lab + 5 min correction); final exact allocations require rehearsal.
- Contract schedule 09:00–12:30 / 13:30–17:00. Respect breaks and sign-in via Digiforma as required.
- Matthias recommends about **35–40 slides per day** and guide says 30–50; slide number is guidance, not a learning objective.

## Session opening
- Introduce instructor, topic objectives and realistic scope; brief round-table levels and goals.
- Verify SSH/Docker/VM readiness at start, after notifying prerequisites at least 7 days ahead per guide.
- Use an early 1-hour TP to gauge actual autonomy.
- Explain that high availability of logical nodes on one physical host is not real independent-host HA.

## Teaching aids
- Course slides based on `Ambient_IT_Template_2025.pptx`.
- Student workbook + instructor solution separate.
- Browser/terminal accessible via secure tunnel; no need for public domains for normal lab tasks.
- Monitoring and GitOps demos use disposable test apps and fake secrets only.
- 5 question QCM with 4 answers and one correct if not already provided, per contract.
- Quiz and satisfaction questionnaire, sign-in and instructor report at end.

## Course validation
Only publish a lab once a second execution from clean snapshot succeeds and its time fits the timetable. Keep an emergency teacher demo if a learner VM becomes unusable.
