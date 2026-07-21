# Post-Visit Handoff (Sanitized Public Example)

Design for end-of-day or post-block sweep of clinical LLM assistant sessions.

**Goal:** Capture source chats to encrypted drive, update structured v2 charts, rebuild summaries, verify, then archive only after proof. Archive-only, never hard-delete without explicit clinician action.

## Key Engineering Shown

- **Mount verification with content check**: Before writes, confirm it's a real mounted encrypted volume (not a shadow dir).
- **Isolated browser**: dedicated in-app browser tab for the clinical LLM assistant account.
- **Content-validity guard**: A saved file must contain actual clinician + assistant turns of clinical content. UI captures or app-shell are rejected. If invalid, leave the live session OPEN and surface immediately (sessions decay fast).
- **Same-day capture**: Do not rely on re-opening saved URLs later.
- **Step by step**: Save raw first → import scripts → verify source-chats dir → build visit-day summary (subjective HPI allowed longer) → update chart.json and longitudinals.
- **Report per-session verification status** before any archive prompt.

This demonstrates careful pipeline for "no patient falls through the cracks", with explicit human gates for destructive actions.

