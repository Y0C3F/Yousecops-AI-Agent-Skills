---
name: rag-chunking-and-eval-auditor
description: Audit and optimize Retrieval-Augmented Generation (RAG) pipelines for accuracy, groundedness, and token efficiency. Use when debugging hallucinated answers, poor retrieval recall, or bloated context injection.
---

# RAG Chunking & Eval Auditor

Diagnose retrieval failures before tuning prompts. Most RAG hallucinations come from bad chunk boundaries or unranked context noise.

## 1. Chunking & Indexing Checks
- **Size & Overlap**: Verify chunks stay in `300–600` tokens with `10–15%` overlap; split on semantic headings (`##`, functions) rather than mid-sentence.
- **Metadata**: Ensure every chunk carries `source`, `title`, `section`, and `updated_at` so stale docs can be filtered before retrieval.

## 2. Retrieval & Context Budget
- **Hybrid Search**: Combine dense embeddings + BM25 lexical search for exact identifiers, error codes, and acronyms.
- **Rerank & Cap**: Retrieve top `20–30` candidates, cross-encoder rerank, and inject only the top `4–6` chunks into the prompt to avoid "lost-in-the-middle" token waste.

## 3. Groundedness & Citation Rubric
- Require inline `[source:section]` citations for every factual claim.
- Enforce abstention: if retrieved chunks lack the answer, return `"Insufficient context"` instead of guessing.
- Track 3 eval metrics on a golden test set: **Context Recall**, **Faithfulness (0–1)**, and **Answer Relevance**.
