---
name: llm-cost-and-model-router
description: Cut LLM API costs by 50-80% using tiered model routing, prompt caching, batch APIs, and strict output schemas without degrading quality. Use when designing AI pipelines or optimizing production LLM spend.
---

# LLM Cost & Model Router

Route every task to the cheapest model tier that meets accuracy, and cache everything static.

## 1. Three-Tier Routing Matrix
- **Tier 1 — Nano / Flash** (classification, extraction, routing, PII redaction, simple summaries): fastest & cheapest; handles ~70% of production volume.
- **Tier 2 — Standard** (structured JSON generation, multi-doc synthesis, routine coding): default workhorse.
- **Tier 3 — Frontier / Reasoning** (novel architecture, hard debugging, complex policy analysis): escalate only when Tier 1/2 confidence or rubric score fails.

## 2. Mandatory Spend Guardrails
- **Prompt Caching**: Keep static system instructions, schemas, and few-shot examples in a stable prefix (`>=1,024` tokens) to trigger provider prefix caching.
- **Batch APIs**: Offload offline evals, nightly enrichment, and bulk tagging to 50%-discounted async batch endpoints.
- **Structured Outputs**: Use strict JSON schemas + `max_tokens` caps to eliminate conversational preamble and retry loops.
- **Idempotency & Dedup**: Hash `(model, normalized_prompt)` in Redis/local cache for deterministic `temperature=0` calls.
