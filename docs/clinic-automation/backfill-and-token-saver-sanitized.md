# Backfill & Token-Saver (Sanitized Public Example)

## Backfill
Rebuilds v2 `chart.json` for established patients from saved source chats when old v1 files are sparse/corrupted.

- Ensures kickoff uses trustworthy structured data.
- Creates chart.json, longitudinal summary, visit history, med/titration summary, etc.
- Safety: only on the encrypted drive; no copy to vault.

## Token-Saver
Token-efficient rewrite mode:
- Patch only changed sections first.
- Preserve unchanged clinical text.
- Output full note only at the end.

Together these show optimization for daily use (cost, speed, fidelity) while keeping the clinical record accurate and complete.

