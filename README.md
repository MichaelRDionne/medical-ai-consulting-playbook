# Medical AI Consulting Playbook

🩺 + 🤖 = "Let's not break the clinic while we try to help it."

Practical checklists and templates for evaluating healthcare AI workflow ideas — built by a psychiatric NP who got tired of "it works in the demo" and started shipping the guardrails instead.

This repo is a public portfolio artifact showing how I think about clinical AI consulting: start with workflow reality, define what the AI should and should not do, protect sensitive data, and keep accountable humans in the loop. (Yes, the humans are the feature, not the bug.)

![Medical AI consulting review matrix](assets/consulting-review-matrix.svg)

The review canvas shows the consulting flow I use for healthcare AI ideas: clarify the workflow, name the data boundary, define the AI role, require human review, and evaluate both value and risk.

## Contents

- `assets/consulting-review-matrix.svg`
- `checklists/phi-safety-checklist.md`
- `checklists/model-evaluation-checklist.md`
- `templates/workflow-intake.md`
- `templates/human-review-plan.md`
- `docs/synthetic-case-review.md`

## Recruiter Quick Scan

This repo shows the consulting side of my work. I am not only interested in building demos; I am interested in deciding whether a healthcare AI workflow is appropriate, safe enough to test, and useful enough to keep.

Why it matters: medical AI consulting is partly technical and partly judgment. The hard questions are often about scope, accountability, missing data, escalation, and evaluation.

## Core Principles

- Use synthetic data for public demos and early prototypes.
- Keep final clinical decisions with qualified humans.
- Separate operational routing from medical judgment.
- Make uncertainty, missing data, and escalation conditions visible.
- Measure usefulness by workflow outcomes, not model novelty.

## Not Medical Advice

This playbook is educational and consulting-oriented. It does not provide diagnosis, treatment recommendations, or legal advice.

## Next Build Ideas

- Add a synthetic case-study review using the workflow intake template.
- Add an AI-output review rubric with pass/fail examples.
- Add a vendor-evaluation checklist for small healthcare practices.
- Add a one-page executive briefing template for non-technical stakeholders.

## Example: Clinic-Day EHR Workflow Automation

See `docs/clinic-automation-workflow.md` for a sanitized public example of end-to-end clinical workflow tooling I built for daily psychiatric NP operations (schedule kickoff, handoff, intake, charting support, recall safety nets).

This demonstrates practical application of the principles in this playbook: clear data boundaries, human review gates, synthetic/public versions for sharing, and focus on real workflow outcomes.

Related public builds:
- clinical-ai-workflow-sandbox
- ai-site-build-showcase
- whatsapp-care-coordination-sandbox

## Built Tools: Clinic Automation & Magic Paste

Public sanitized examples of production clinical workflow tooling:

- `docs/clinic-automation/` — kickoff, handoff, intake, backfill + token-saver. Shows schedule parsing, encrypted-drive safety, v2 chart requirements, content-validity guards, same-day capture discipline, human sign gates, and token-efficient rewrites.
- `examples/pasted-text/pasted-text.ts` — reusable TS utility for detecting long pasted content (e.g. full schedules or notes), generating summaries/previews, and cleanly appending or inserting as separate blocks. Used in command-centre UIs.

These demonstrate real engineering for healthcare ops: clear boundaries, auditability, "never lose the source", and UI affordances that make the clinician's life easier. All sensitive details removed.

See the checklists and templates in this repo for how such builds are reviewed.
## Quick Note for Reddit & Recruiters

If you're here from r/clinicalAI, r/healthIT, or a job posting: hi! I spend my days actually seeing patients and my nights turning "this workflow is painful" into "here's a runnable prototype with the guardrails built in."

Everything here uses synthetic data. The goal isn't to replace judgment — it's to make the safe next action obvious.

Professional? Yes. Playful? Only when it helps people actually remember the safety part.

## One Weird Trick (that isn't weird at all)

I treat every AI output as "draft that needs a human signature." The tools I build are boring on purpose: they surface uncertainty, route to review, and log what happened. Boring is safe. Safe is scalable.

Want to chat about clinical ops tooling, human-in-the-loop patterns, or why most "AI for clinicians" demos die in the real clinic? Reach out.

