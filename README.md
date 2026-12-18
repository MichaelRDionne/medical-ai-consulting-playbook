# Medical AI Consulting Playbook

🩺 + 🤖 = "Let's not break the clinic while we try to help it."

Before you build an AI tool for a clinic, someone has to answer the boring questions. What does this workflow actually look like on a bad day? What data will the AI see, and where is it allowed to go? Who signs off before anything reaches a patient? What happens when the model is confidently wrong?

This repo is my working answer set — the checklists and templates I use to decide whether a healthcare AI idea is appropriate, safe enough to test, and useful enough to keep. Built by a psychiatric NP who got tired of "it works in the demo" and started shipping the guardrails instead.

![Medical AI consulting review matrix](assets/consulting-review-matrix.svg)

The review canvas above is the whole method in one picture: clarify the workflow, name the data boundary, define the AI role, require human review, and evaluate both value and risk.

## Quickstart

Nothing to install beyond Python 3.10+ and (for the TypeScript example) Node 22.18+.

```bash
git clone https://github.com/MichaelRDionne/medical-ai-consulting-playbook
```

```bash
cd medical-ai-consulting-playbook
```

```bash
python3 -m unittest discover -s tests -v
```

```bash
node --test tests/pasted-text.test.mjs
```

To score your own (synthetic) vendor eval: copy `examples/fictional-vendor-assessment/synthetic_eval_results.json`, edit the numbers, and run `python3 examples/fictional-vendor-assessment/generate_assessment.py`. Any critical failure, dose error, hallucinated medication, unapproved action, or non-fail-closed audit log forces **NO-GO**. `--check` exits non-zero if the committed `VENDOR-ASSESSMENT.md` is out of date with the JSON.

For a paper review, start with `templates/workflow-intake.md`, then `checklists/phi-safety-checklist.md`, then `templates/vendor-review.md`.

## Core principles

- Use synthetic data for public demos and early prototypes.
- Keep final clinical decisions with qualified humans.
- Separate operational routing from medical judgment.
- Make uncertainty, missing data, and escalation conditions visible.
- Measure usefulness by workflow outcomes, not model novelty.

Evaluating healthcare AI is partly technical and partly judgment. The hard questions are rarely about the model — they're about scope, accountability, missing data, and what happens at the escalation boundary.

## Contents

- `assets/consulting-review-matrix.svg` — the one-page review canvas
- `checklists/phi-safety-checklist.md`
- `checklists/model-evaluation-checklist.md`
- `templates/workflow-intake.md`
- `templates/human-review-plan.md`
- `templates/vendor-review.md` — score a healthcare AI vendor on data boundary, PHI, human review, eval evidence, escalation, and implementation risk
- `docs/synthetic-case-review.md`

## Worked example: clinic-day EHR workflow automation

The principles above aren't hypothetical — I run tooling built on them every working day. Public, sanitized versions live in this repo:

- `docs/clinic-automation-workflow.md` — end-to-end clinical workflow tooling for daily psychiatric NP operations: schedule kickoff, post-visit handoff, new-patient intake, charting support, recall safety nets.
- `docs/clinic-automation/` — the deeper cut: kickoff, handoff, intake, backfill, and token-saver flows. Shows schedule parsing, encrypted-drive safety, structured charts as the source of truth, content-validity guards, same-day capture discipline, and human sign gates.
- `examples/pasted-text/pasted-text.ts` (tests in `tests/pasted-text.test.mjs`) — a reusable TypeScript utility for detecting long pasted content (a full schedule, a long note), summarizing it, and inserting it as clean separate blocks in a command UI.

What these demonstrate: clear data boundaries, auditability, "never lose the source," human review at every irreversible step, and UI affordances that make daily work faster while keeping the clinician in control. All examples are synthetic or sanitized; full internal versions stay private.

Related public build: [ai-site-build-showcase](https://github.com/MichaelRDionne/ai-site-build-showcase)

## The one design rule

I treat every AI output as a draft that needs a human signature. The tools I build are boring on purpose: they surface uncertainty, route to review, and log what happened. Boring is safe. Safe is scalable.

## Not medical advice

This playbook is educational and consulting-oriented. It does not provide diagnosis, treatment recommendations, or legal advice.

## Next build ideas

- An AI-output review rubric with pass/fail examples.
- A one-page executive briefing template for non-technical stakeholders.

## If you're here from a job posting

Hi! I spend my days seeing patients and my nights turning "this workflow is painful" into a runnable prototype with the guardrails built in. Want to talk clinical ops tooling, human-in-the-loop patterns, or why most "AI for clinicians" demos die in the real clinic? Reach out.


## Fictional Vendor Assessment Example
- [`examples/fictional-vendor-assessment/VENDOR-ASSESSMENT.md`](examples/fictional-vendor-assessment/VENDOR-ASSESSMENT.md): complete synthetic assessment generated from [`synthetic_eval_results.json`](examples/fictional-vendor-assessment/synthetic_eval_results.json) via [`generate_assessment.py`](examples/fictional-vendor-assessment/generate_assessment.py), with automatic **NO-GO** enforcement on any critical failure, dose error, hallucinated medication, unapproved action, or non-fail-closed audit log.
- Run tests: `python3 -m unittest discover -s tests -v` and `node --test tests/pasted-text.test.mjs`.
