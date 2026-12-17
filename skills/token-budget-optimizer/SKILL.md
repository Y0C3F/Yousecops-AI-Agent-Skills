---
name: token-budget-optimizer
description: Concrete protocol to cut LLM coding-agent token consumption by 40-70% without sacrificing accuracy. Use on large repositories, long debugging sessions, or when the user asks to optimize tokens, reduce API cost, or speed up agent turns.
---

# Token Budget Optimizer

Reduce input and output token spend while preserving 100% factual accuracy.

## 1. Search Before Reading
- Never read whole files blindly. Locate exact symbols/lines first (`rg -n`, `Select-String`, `grep -rn`).
- Read only targeted line slices (`StartLine`–`EndLine`, typically 40–120 lines around the target).
- Never re-read unchanged lines already present in the current context.

## 2. Batch & Parallelize Tool Calls
- Issue independent read-only searches/reads in a single parallel turn rather than sequential 1-by-1 calls (each extra turn re-sends the entire conversation history).
- Combine related shell checks into one command instead of separate invocations.

## 3. Trim Verbose Outputs
- Truncate noisy command outputs (`Select-Object -First 40`, `| head -n 40`) for logs, `npm`/`pip` installs, and large JSON dumps.
- Filter test runners to the failing file/case first (`pytest -k`, `jest <file>`) before running the full suite.

## 4. Keep Workspace `.llmignore` Clean
Exclude generated artifacts from context indexing:
`node_modules/`, `.venv/`, `dist/`, `build/`, `*.min.js`, `*.lock`, `coverage/`, `.pytest_cache/`.

## 5. Concise Output Contract
- Lead with the result or diff summary; avoid repeating file contents already shown in tool output.
- Use `file:line` references instead of pasting multi-page code blocks.
