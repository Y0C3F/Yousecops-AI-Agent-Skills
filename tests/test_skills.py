#!/usr/bin/env python3
"""Automated validation for Yousecops-AI-Agent-Skills."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from estimate_tokens import estimate_tokens  # noqa: E402

EXPECTED_SKILLS = [
    "token-budget-optimizer",
    "context-compactor",
    "smart-codebase-mapper",
    "diff-first-code-reviewer",
    "log-and-error-triage",
    "prompt-and-skill-linter",
    "rag-chunking-and-eval-auditor",
    "llm-cost-and-model-router",
    "security-pr-checklist",
    "ci-workflow-debugger",
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    assert len(lines) >= 4 and lines[0].strip() == "---", "Missing opening YAML frontmatter"
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    assert end_idx is not None, "Missing closing YAML frontmatter"
    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    body = "\n".join(lines[end_idx + 1 :]).strip()
    return meta, body


def main() -> int:
    for skill in EXPECTED_SKILLS:
        skill_path = ROOT / "skills" / skill / "SKILL.md"
        assert skill_path.exists(), f"Missing skill file: {skill_path}"
        content = skill_path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(content)
        assert meta.get("name") == skill, f"Frontmatter name mismatch in {skill}"
        assert len(meta.get("description", "")) >= 25, f"Description too short in {skill}"
        assert len(body) >= 150, f"Skill body too short in {skill}"
        toks = estimate_tokens(content)
        assert toks < 600, f"Skill {skill} is too bloated ({toks} tokens; target < 600)"
        print(f"OK {skill:<26} (~{toks} tokens)")

    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "estimate_tokens.py"), str(ROOT)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"CLI failed: {proc.stderr}"
    assert "Total:" in proc.stdout

    proc_json = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "estimate_tokens.py"), str(ROOT), "--json"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_json.returncode == 0, f"CLI --json failed: {proc_json.stderr}"
    assert '"total_tokens"' in proc_json.stdout
    print("\nALL SKILL & CLI TESTS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
