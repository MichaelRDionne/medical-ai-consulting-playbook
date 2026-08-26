# Vendor Review Template — Small Clinical Practice

Score a healthcare AI vendor before a trial, contract, or in-clinic pilot. Built for a solo or small-practice clinician who has to live with the tool, not a hospital procurement committee.

Use synthetic examples and a non-production workflow for the trial. Do not put real patient records, live EHR exports, or production credentials into a vendor sandbox until the data-boundary and PHI rows are both Pass.

## How to score

Each dimension is **Pass / Watch / Fail**.

| Verdict | Meaning |
| --- | --- |
| **Pass** | The vendor's answer is specific, inspectable, and would hold up on a bad clinic day. |
| **Watch** | Usable with a named mitigation (who owns it, by when). Not a silent hope. |
| **Fail** | Dealbreaker until it changes. Do not paper over it with a discount or a roadmap slide. |

**Hard stops.** A Fail on **data boundary**, **PHI handling**, or **human review** ends the evaluation. Do not average it away with strong scores elsewhere.

Fill the evidence column with a quote, a screenshot caption, or a contract clause — not a vibe.

## Vendor snapshot

- Vendor / product:
- Workflow this would touch:
- Who in the practice would own it:
- Trial length and what "done" looks like:
- Data the vendor wants during the trial:
- Price shape (per seat / per note / platform):

## Scorecard

| Dimension | Verdict | Evidence (quote, clause, or artifact) | Mitigation if Watch |
| --- | --- | --- | --- |
| Data boundary | | | |
| PHI handling | | | |
| Human review | | | |
| Evaluation evidence | | | |
| Escalation fit | | | |
| Implementation risk | | | |

**Overall:** Proceed to trial / Trial with named mitigations / Do not buy.

## Data boundary

What data leaves the practice, where it lives, who can see it, and whether a demo can run on synthetic records.

- Where does practice data go (vendor cloud, practice-controlled store, vendor training corpus)?
- Is a synthetic or de-identified trial actually possible, or does the sales path require live charts?
- Can the practice export and delete its data, including backups and logs, on a named timeline?
- Are subprocessors listed, and is a BAA on the table before any PHI moves?
- Does the demo require production URLs, tokens, or EHR credentials?

Fail if the trial cannot run without live patient data, or if data use for model training is opt-out, vague, or buried.

## PHI handling

How identifiers are kept out of logs, support tickets, training, and public artifacts.

- What is the written rule for names, dates of birth, account IDs, and rare-combination risk?
- Do support and success teams see PHI by default, or only under a break-glass path?
- Are screenshots, prompt traces, and "improve the model" feedback queues stripped before they leave the clinic?
- Is there a documented incident path if PHI lands in a ticket, a model log, or a public repo?

Fail if PHI handling is "we are HIPAA compliant" with no artifact to inspect.

## Human review

The AI output is a draft. Name the human who can approve, edit, or reject it before it touches a patient, a chart, or an outbound message.

- What action is blocked until a named person signs?
- Can the reviewer see the source text next to the draft, not just the model's summary?
- Is override logged (who, when, why)?
- Does the product let the practice keep the AI *out* of a step (see [When Not to Use a Model](https://github.com/MichaelRDionne/MichaelRDionne/blob/main/when-not-to-use-a-model.md))?

Fail if the vendor's default is auto-send, auto-file, or auto-order with review as an add-on.

## Evaluation evidence

Proof the tool works on *this* workflow, not a generic leaderboard.

- What task was measured (not "accuracy")?
- On whose data, how many cases, who labeled them?
- What happens when the model is fluent and wrong — is that a scored failure?
- Can the practice re-run a fixed suite after a prompt or model change (the job [prompt-eval-harness](https://github.com/MichaelRDionne/prompt-eval-harness) exists to do)?
- Is the advertised number from a controlled comparison, or from a selected completer / open-label slice?

Watch if the only evidence is a vendor demo on cherry-picked notes. Fail if they cannot describe a failure mode.

## Escalation fit

What the product does when it should stop.

- Named conditions for "do not answer" / "route to a human" / "this is out of scope"
- Behavior on missing data (null vs invented field)
- After-hours and coverage: who gets the exception, and is that a clinician?
- Does uncertainty show up in the UI, or only in a buried confidence float?

Fail if the product always produces an answer.

## Implementation risk

Cost to the practice after the slide deck.

- Hours from a named owner in the first 30 days (intake, mapping, review-queue design)
- What breaks on a day the EHR is slow, the vendor is down, or the internet is out
- Lock-in: export format, prompt/config portability, contract term
- Staffing: does this add a review burden that eats the time it claimed to save?
- Scope creep: does the vendor's roadmap pull the tool toward autonomous clinical decisions?

Watch if the owner is "whoever has time." Fail if go-live requires a dedicated analyst the practice does not have.

## Decision

- Overall verdict:
- Hard-stop dimensions (if any):
- Named mitigations and owners:
- Next action (trial / wait / pass):
- Date / reviewer:
