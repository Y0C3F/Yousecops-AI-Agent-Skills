---
name: log-and-error-triage
description: Deduplicate noisy logs and stack traces, isolate the root-cause frame, and produce a minimal reproduction, targeted patch, and regression test with minimal token waste.
---

# Log & Error Triage

Turn megabyte logs and repetitive stack traces into an actionable fix in one pass.

## Workflow
1. **Extract First & Distinct Errors**: Ignore cascading retries; capture the *earliest* non-library failure frame and deduplicate repeated error signatures.
2. **Isolate Trigger**: Identify exact `file:line`, input/payload, and environment condition.
3. **Verify Before Patching**: Read only the failing function (±30 lines) and its test file.
4. **Fix & Guard**: Apply the smallest root-cause fix (never silence exceptions) and add a regression test reproducing the original failure.

## Output Format
- **Root Cause**: 1–2 sentences + `file:line`.
- **Minimal Repro**: Exact command or input that triggers the bug.
- **Fix & Verification**: Patch summary + exact test command output after the edit.
