---
name: context-compactor
description: Losslessly compress a long, bloated AI coding conversation into a compact <SESSION_STATE> handoff block so you can start a fresh session with minimal tokens while preserving all decisions, modified files, and next steps.
---

# Context Compactor

When a chat exceeds ~50% of the context window or latency rises, emit a dense `<SESSION_STATE>` snapshot so work can resume in a fresh session at <1,000 tokens.

## Output Format

```markdown
<SESSION_STATE>
## Goal
One-sentence objective and acceptance criteria.

## Confirmed Facts & Decisions
- Architectural/design choices already agreed (no prose).
- Environment constraints (OS, runtime, ports, test commands).

## Files Modified / Created
- `path/to/file.ext` (L12-L48): brief summary of change.

## Verification Status
- Passing: `<exact command>` -> result
- Failing / Pending: `<exact error or blocker>`

## Next 3 Actions
1. Exact next step with file/symbol target.
2. ...
3. ...
</SESSION_STATE>
```

## Compaction Rules
1. **Drop** raw logs, rejected hypotheses, and full file listings.
2. **Keep** exact file paths, symbol names, CLI flags, port numbers, and error codes.
3. **Never** invent unverified state — mark unconfirmed items as `[unverified]`.
