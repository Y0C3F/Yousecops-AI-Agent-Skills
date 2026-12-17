---
name: diff-first-code-reviewer
description: High-signal pull-request and git-diff code review focused on correctness, security, performance, and missing tests without filler prose. Use when reviewing PRs, staged changes, or commits.
---

# Diff-First Code Reviewer

Review changes strictly from the diff and surrounding context—never guess behavior of unread code.

## Inspection Order
1. Run `git diff --stat` and `git diff` (or inspect changed hunks only).
2. Read only the immediate caller/callee functions needed to verify invariants.

## Review Rubric (Severity Order)
- **Blocker**: Logic bugs, data loss, race conditions, auth/injection flaws, broken backwards compatibility.
- **Major**: Unhandled error paths, N+1 queries, memory leaks, missing input validation, missing regression tests.
- **Minor**: Duplicated logic that should share a helper, unclear naming, dead code.
- **Nit**: Formatting or optional style polish (keep to ≤2 items).

## Output Format
1. **Verdict**: `Approve` | `Request Changes` | `Comment` (1 line).
2. **Findings**: `[Severity] path/to/file:line — Issue → Concrete fix`.
3. **Test Gaps**: Exact edge cases not covered by tests.
4. **Zero Filler**: Omit praise and restatements of what the diff already says.
