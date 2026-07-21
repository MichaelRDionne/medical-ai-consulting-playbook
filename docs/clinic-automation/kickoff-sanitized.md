# Clinic-Day Kickoff (Sanitized Public Example)

This documents the design and implementation thinking behind a slash-command tool for kicking off a full clinic day in a cloud-based EHR.

**Core idea:** Turn a pasted schedule into ready-to-use, patient-specific LLM prompts on an encrypted drive, with strong safety, mount checks, v2 chart requirements, and content-validity gates. All patient data stays on the encrypted volume. The tool is for the clinician; AI assists with prep and synthesis.

## Key Principles Shown in the Build

- **Mount & preflight gate**: Always verify the encrypted Patient Drive is mounted before any read/write. Fail fast if not.
- **Schedule parsing**: Extract time, name, visit type, location, remarks from pasted text. Write artifacts only to the drive.
- **Patient resolution**: Match to folders on drive. Mark NEW_OR_UNRESOLVED instead of guessing.
- **V2 chart requirement**: Established patients must have clean `chart.json` + longitudinal summary. Otherwise mark for backfill.
- **Prompt packet**: Build structured prompts with BLUF, LAST, TODAY, WATCH, VERIFY FIRST, full history, JSON at bottom.
- **Launch in isolated browser**: Use in-app browser for the clinical LLM assistant account only. Never mix with personal Chrome unless explicitly approved.
- **Final report**: Only counts and folder path. No patient data in the response.

This shows engineering for real clinical ops: safety, auditability, "never lose the chart", human judgment always in control.

See the full playbook for how such tools are evaluated in a consulting context (data boundaries, human review, value vs risk).

