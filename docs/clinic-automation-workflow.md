# Clinic-Day EHR Automation

Public portfolio example of building practical, human-in-the-loop automation for a psychiatric NP clinical workflow using a cloud-based EHR + an encrypted patient-records drive + a HIPAA-eligible clinical LLM assistant.

**Goal of this work:** Reduce friction in daily clinic operations while keeping all clinical judgment, final decisions, and PHI handling with the qualified clinician. All patient data stays on the encrypted drive. No PHI leaves the controlled environment.

## Key Tools Built

### /clinic-kickoff
- Paste today's EHR schedule.
- Parses the schedule to identify today's patients.
- Builds patient-specific kickoff prompts on the encrypted patient-records drive.
- Stages/ launches verified clinical LLM assistant sessions with the right context.
- Standing authorization covers reading from the practice's encrypted patient drive for this purpose only.

Example flow (sanitized):
```
 /clinic-kickoff
[PASTED SCHEDULE TEXT]
```

This stages the day so the clinician can jump into prepped chats with full chart context already summarized where needed.

### /clinic-handoff (end-of-day / post-visit)
- Sweep open clinical LLM assistant sessions.
- Save to the encrypted patient drive.
- Update v2 chart.json files.
- Rebuild longitudinal summaries.
- Verify backups.
- Archive only after verification (never hard-delete).

### /clinic-intake (new patient)
- Pull full chart from the EHR.
- Assemble new clinical LLM assistant session.
- Run pre-visit chart-review prompt.
- Land durable initial chart on the encrypted patient drive.

### /clinic-backfill
- Rebuild missing or corrupted v2 chart.json from saved source chats.
- Ensures kickoff doesn't rely on broken handoffs.

### /clinic-token-saver
- Token-saving rewrite mode: patch only changed sections first.
- Preserve unchanged clinical text.
- Only output full note at the end.

### Additional supporting tools
- Schedule-to-calendar: parse a pasted schedule (text or screenshot) → create calendar blocks (dedupe-first).
- Recall dashboard and app for "no patient falls through the cracks" (overdue, due soon, etc.).
- Charting templates and superbill logic for psych visits (E/M selection, etc.).

## Design Principles Applied
- All PHI stays on encrypted volume.
- AI assists with synthesis, summaries, and drafting — clinician owns the final note and decisions.
- Synthetic data used for any public examples.
- Human review gates built in at every step.
- Focus on real workflow friction (schedule paste, handoff, intake) rather than flashy features.
- Built iteratively with heavy use of red-teaming for failure modes (auth issues, capture problems, billing code drift, etc.).

## What this demonstrates
- End-to-end workflow automation thinking for real clinical operations.
- Careful separation of concerns (EHR surface vs. encrypted drive vs. LLM surface).
- Production-grade attention to auditability, backup, and "never lose the chart."
- Experience turning daily pain points into reusable slash-command tools and supporting scripts.
- Sanitized public version — full internal versions include additional safeguards and PHI-specific handling kept private, and no identifying details about any specific employer, practice, or EHR vendor are included here.

This body of work (along with clinical-preceptorship-site automation and other clinical AI experiments) shows active building across healthcare operations tooling, AI-assisted workflows, and safe human-in-the-loop systems.

See also the `medical-ai-consulting-playbook` checklists for how these tools would be evaluated in a consulting context.
