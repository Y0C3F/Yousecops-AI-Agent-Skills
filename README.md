# Yousecops-AI-Agent-Skills

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Token Optimized](https://img.shields.io/badge/Token%20Budget-40--70%25%20Saved-10b981.svg)
![Compatible](https://img.shields.io/badge/Agents-Antigravity%20%7C%20Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Gemini%20CLI-6366f1.svg)

**General-purpose, token-optimized `SKILL.md` collection, Live Token & Cost Calculator, and Python CLI** for AI coding agents. Designed to cut LLM token waste by 40–80%, optimize RAG retrieval, route LLM tiers for cost efficiency, map unfamiliar codebases fast, and run high-signal diff reviews across **Antigravity, Claude Code, Cursor, OpenAI Codex, and Gemini CLI**.

- **Live Web Tool (GitHub Pages):** `https://y0c3f.github.io/Yousecops-AI-Agent-Skills/`

---

## Included Skills (`skills/*/SKILL.md`)

| Skill | Purpose | Footprint |
| :--- | :--- | :--- |
| [`token-budget-optimizer`](skills/token-budget-optimizer/SKILL.md) | Search-before-read, line-range reads, parallel batching, output trimming & `.llmignore` hygiene | ~280 tokens |
| [`context-compactor`](skills/context-compactor/SKILL.md) | Losslessly compress bloated chats into a `<SESSION_STATE>` handoff block | ~240 tokens |
| [`smart-codebase-mapper`](skills/smart-codebase-mapper/SKILL.md) | Map any unfamiliar repository in <5 tool calls + Mermaid architecture diagram | ~220 tokens |
| [`diff-first-code-reviewer`](skills/diff-first-code-reviewer/SKILL.md) | High-signal `git diff` review rubric (`Blocker / Major / Minor / Nit`) with zero filler | ~230 tokens |
| [`log-and-error-triage`](skills/log-and-error-triage/SKILL.md) | Deduplicate stack traces, isolate root cause, produce minimal repro + regression test | ~210 tokens |
| [`prompt-and-skill-linter`](skills/prompt-and-skill-linter/SKILL.md) | Audit & compress bloated `CLAUDE.md` / `AGENTS.md` / `SKILL.md` instructions | ~250 tokens |
| [`rag-chunking-and-eval-auditor`](skills/rag-chunking-and-eval-auditor/SKILL.md) | Audit RAG chunking, hybrid BM25+vector retrieval, reranking & groundedness | ~340 tokens |
| [`llm-cost-and-model-router`](skills/llm-cost-and-model-router/SKILL.md) | Cut LLM API spend by 50–80% via 3-tier routing, prefix caching & batch APIs | ~320 tokens |
| [`security-pr-checklist`](skills/security-pr-checklist/SKILL.md) | Fast PR security scan for secrets, IDOR/RBAC, injection & CSV/XLSX formula guards | ~310 tokens |
| [`ci-workflow-debugger`](skills/ci-workflow-debugger/SKILL.md) | Diagnose failing GitHub Actions workflows, cache misses & OS/path drift fast | ~290 tokens |

---

## Quick Install

Clone and copy any skill folder into your agent's skills directory:

```bash
git clone https://github.com/Y0C3F/Yousecops-AI-Agent-Skills.git

# Antigravity / Gemini CLI / Codex / Claude Code (project-local)
mkdir -p .gemini/skills && cp -r Yousecops-AI-Agent-Skills/skills/* .gemini/skills/
# or for Claude Code:
mkdir -p .claude/skills && cp -r Yousecops-AI-Agent-Skills/skills/* .claude/skills/
```

---

## Zero-Dependency Token Estimator CLI

Measure the token footprint of any repository, prompt, or `SKILL.md` file before loading it into context:

```bash
python scripts/estimate_tokens.py .
```

## Automated Tests

```bash
python tests/test_skills.py
```

## License

MIT — © 2026 **Y0C3F**
