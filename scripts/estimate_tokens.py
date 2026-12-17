#!/usr/bin/env python3
"""Zero-dependency token budget estimator for repositories, prompts, and SKILL.md files."""

import argparse
import json
import os
import sys
from pathlib import Path

IGNORE_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".pytest_cache",
    "coverage",
}

TEXT_EXTENSIONS = {
    ".md", ".txt", ".py", ".js", ".ts", ".tsx", ".jsx", ".json", ".yaml",
    ".yml", ".toml", ".html", ".css", ".sh", ".ps1", ".sql", ".go", ".rs",
}


def estimate_tokens(text: str) -> int:
    """Fast cross-model token approximation (~4 chars/token + whitespace guard)."""
    if not text:
        return 0
    return max(1, round(len(text) / 4))


def scan_path(target: Path) -> list[tuple[str, int, int]]:
    results: list[tuple[str, int, int]] = []
    if target.is_file():
        content = target.read_text(encoding="utf-8", errors="ignore")
        results.append((str(target), len(content.splitlines()), estimate_tokens(content)))
        return results

    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for fname in files:
            fpath = Path(root) / fname
            if fpath.suffix.lower() not in TEXT_EXTENSIONS:
                continue
            try:
                content = fpath.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            rel = str(fpath.relative_to(target))
            results.append((rel, len(content.splitlines()), estimate_tokens(content)))
    results.sort(key=lambda x: x[2], reverse=True)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Estimate LLM token footprint of files or repos.")
    parser.add_argument("path", nargs="?", default=".", help="File or directory to scan")
    parser.add_argument("--top", type=int, default=15, help="Number of largest files to display")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()

    target = Path(args.path).resolve()
    if not target.exists():
        print(f"Error: path not found: {target}", file=sys.stderr)
        return 1

    rows = scan_path(target)
    total_tokens = sum(r[2] for r in rows)
    if args.json:
        payload = {
            "root": target.name,
            "file_count": len(rows),
            "total_tokens": total_tokens,
            "top_files": [{"file": r[0], "lines": r[1], "tokens": r[2]} for r in rows[: args.top]],
        }
        print(json.dumps(payload, indent=2))
        return 0

    print(f"Scanned {len(rows)} text files in {target.name} | Total: ~{total_tokens:,} tokens\n")
    print(f"{'File':<55} {'Lines':>7} {'~Tokens':>10}")
    print("-" * 74)
    for rel, lines, toks in rows[: args.top]:
        print(f"{rel[:54]:<55} {lines:>7} {toks:>10,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
