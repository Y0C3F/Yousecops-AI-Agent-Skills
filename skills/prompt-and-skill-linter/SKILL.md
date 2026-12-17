---
name: prompt-and-skill-linter
description: Audit and compress bloated system prompts, CLAUDE.md, AGENTS.md, or SKILL.md files to remove fluff, eliminate contradictions, sharpen triggers, and report exact before/after token savings.
---

# Prompt & Skill Linter

Keep agent instructions crisp, deterministic, and token-light.

## Audit Checklist
1. **Trigger Clarity**: Does `description` state *what* the skill does and *when* to invoke it?
2. **Token Bloat**: Flag repetitive examples, motivational filler, and restatements of standard tool docs.
3. **Contradictions**: Flag conflicting rules (e.g., "never edit X" vs "always update X").
4. **Actionability**: Convert vague advice ("write good code") into verifiable checks ("run `npm test` after edits").

## Output Format
1. **Token Budget**: `Before: ~X tokens → After: ~Y tokens (-Z%)`.
2. **Issues Found**: Bullet list of bloat, ambiguity, or conflicts.
3. **Compressed Rewrite**: Drop-in replacement preserving 100% of real constraints.
