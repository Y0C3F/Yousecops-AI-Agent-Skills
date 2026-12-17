---
name: smart-codebase-mapper
description: Map any unfamiliar repository in under 5 tool calls with minimal tokens. Produces stack summary, entrypoints, build/test commands, and a clean Mermaid architecture diagram.
---

# Smart Codebase Mapper

Onboard onto an unknown codebase fast without burning tokens reading every file.

## 5-Call Mapping Workflow
1. **Top-level layout**: List root files + `src/` (depth 2), ignoring `node_modules`, `.git`, `dist`, `.venv`.
2. **Manifest & scripts**: Read `package.json`, `pyproject.toml`, `Cargo.toml`, or `go.mod` for dependencies and exact `build`/`test`/`lint` commands.
3. **Entrypoints**: Locate `main`, `app`, `index`, `server`, or `router` files via filename/symbol search.
4. **Data & Boundaries**: Identify DB/storage layer, external APIs, and auth/config files.
5. **Synthesize**: Output a compact map (no raw file dumps).

## Deliverable Template
- **Stack**: Language, runtime, framework, storage.
- **Entrypoints**: `path:symbol` list.
- **Commands**: `install`, `dev`, `test`, `build`.
- **Architecture**: 1 small `mermaid` `flowchart LR` (≤12 nodes).
- **Key Risks / Tech Debt**: Only directly observed items.
