---
name: ci-workflow-debugger
description: Diagnose failing GitHub Actions workflows, flaky CI jobs, dependency cache misses, and runner OS/path mismatches with minimal log reads and targeted YAML fixes.
---

# CI Workflow Debugger

Isolate failing CI steps fast without dumping thousands of lines of build logs.

## 1. Triage Order
1. **Identify First Failing Step**: Locate the exact step name, exit code, and runner OS (`ubuntu-latest`, `windows-latest`, `macos-latest`).
2. **Check Environment Drift**: Compare local vs. CI runtime versions (`node -v`, `python --version`), missing env vars/secrets, and case-sensitive Linux paths.
3. **Check Permissions & Triggers**: Verify `permissions:` (`contents: read`, `pages: write`) and branch filters (`branches: [main]`).

## 2. Common High-Signal Fixes
- **Cache Key Misses**: Use `hashFiles('**/package-lock.json')` or `requirements.txt` rather than static keys.
- **Cross-Platform Scripts**: Replace POSIX-only `&&` or `rm -rf` in `windows-latest` runners with `shell: bash` or PowerShell-safe commands.
- **Flaky Timeouts**: Add `--retry` or explicit `timeout-minutes: 10` per job so hung steps fail fast.

## 3. Output Format
`[CI Failure] workflow:job:step -> Root Cause -> Exact YAML Patch + Local Repro Command`
