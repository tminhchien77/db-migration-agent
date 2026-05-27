# Review Checklists

## General Review Checklist

- Does the change match the linked issue?
- Is the out-of-scope boundary respected?
- Does it preserve source-of-truth policy?
- Are risky behaviors explicitly refused?
- Are logs and outputs sanitized?
- Are tests or verification steps documented?
- Is follow-up work captured?

## Security Review Checklist

- Are credentials absent from code, docs, tests, prompts, logs, and fixtures?
- Are connection strings absent or fully placeholder-based?
- Are production rows absent?
- Are secret-like values redacted before model calls?
- Do errors avoid leaking sensitive values?
- Are policy failures hard stops?

## Database Access Review Checklist

- Is database access necessary for this phase?
- Is the connection role checked?
- Is the operation allowed for that role?
- Is SQL Server access read-only?
- Is data row scan blocked?
- Is PostgreSQL apply limited to sandbox?
- Is sandbox apply confirmation required?
- Are non-sandbox targets tested and refused?

## Model Runtime Review Checklist

- Is redaction enforced before model calls?
- Is the prompt built from approved artifacts?
- Are prompt templates versioned or identified?
- Are model outputs treated as drafts?
- Are model call logs sanitized?
- Does the model receive only metadata/object definitions, not rows?

## CLI Review Checklist

- Is the command name and purpose clear?
- Does the command do only one stage?
- Are dry-run and refusal paths predictable?
- Are errors actionable and sanitized?
- Does the command write artifacts in expected locations?
- Does it avoid hidden side effects?

## Prompt Review Checklist

- Does the prompt repeat core safety constraints?
- Does it ask for assumptions and risky constructs?
- Does it avoid production apply instructions?
- Does it tell the model not to request credentials?
- Does it handle level 3 objects conservatively?

## Documentation Review Checklist

- Is the document actionable?
- Does it avoid vague safety language?
- Does it define allowed and disallowed behavior?
- Does it point to the right owner or agent?
- Does it avoid expanding product scope?

## Merge Blockers

Block the change if:

- Real credentials are present.
- Production apply is possible.
- Sandbox apply lacks confirmation.
- Production data rows are included.
- Model calls can receive secrets.
- A high-risk phase is implemented before its safety gate.
- The PR hides unrelated changes.

