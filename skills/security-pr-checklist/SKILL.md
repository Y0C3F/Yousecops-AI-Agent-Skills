---
name: security-pr-checklist
description: Fast, high-signal security review checklist for Pull Requests and code diffs covering secrets, authz, injection, SSRF, and unsafe deserialization with minimal tokens.
---

# Security PR Checklist

Scan changed hunks in a Pull Request for high-impact vulnerabilities without false-positive noise.

## 1. Secrets & Credentials
- Check for hardcoded API keys, JWT secrets, private keys, or `.env` additions.
- Verify logs and error responses never echo bearer tokens, passwords, or PII.

## 2. Authentication & Authorization (IDOR / RBAC)
- Confirm every new or modified endpoint enforces authentication and tenant/owner authorization (`orgId` / `userId` check, not just `auth != null`).
- Check state-changing routes for CSRF or missing role checks.

## 3. Injection & Input Boundaries
- **SQL / NoSQL**: Parameterized queries only; flag string interpolation.
- **XSS / HTML**: Flag `dangerouslySetInnerHTML`, `innerHTML`, or unescaped template rendering of user input.
- **Command / Path Traversal**: Flag `shell=True`, `exec`, or unsanitized `path.join` from user-controlled filenames.
- **CSV / Excel Export**: Verify cells starting with `=`, `+`, `-`, `@` are neutralized.

## 4. Output Format
`[Severity: Critical|High|Medium] file:line — Vulnerability -> Minimal Remediation`
