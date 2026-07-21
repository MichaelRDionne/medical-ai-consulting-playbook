# New-Patient Intake (Sanitized Public Example)

For initial evaluation of a new patient.

**Flow (high level):** Resolve in EHR → capture Summary + Print packet + Documents (with harness) → write durable to encrypted drive first → THEN assemble into a clinical LLM assistant session → run pre-visit review prompt → land initial chart.

## Important Build Notes (sanitized)

- Strong manual gates: payload-reality check (open a captured doc and confirm it's real clinical, not app shell), wrong-chart guard (verify identity before capture), OCR spot-check, human sign gate.
- Status note: At time of writing, Documents capture had a known issue returning app-shell instead of real docs (false PASS in manifest). The tool documents the bug, blocks real use until fixed, and points to the fix path (content-validity guard + authenticated fetch).
- Print-packet path is separate and not implicated in that bug.
- Order matters: capture to drive (durable) before LLM step, so if LLM fails the chart is safe.

Shows defensive design, explicit callouts of limitations, and pipeline thinking for new patient onboarding.

