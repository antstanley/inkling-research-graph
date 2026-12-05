---
type: Research Paper
title: "A Systematic Analysis of Chunking Strategies for Reliable Question Answering"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2601.14123v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 09f59a7dec8cdb682031851add13982faa01c7030a19577a39cf21e38e167c90
reviewed_chunks: 2
extracted_characters: 12112
source_id: source-9d779aaff8f64bdaa2e218613445eb5cd4a49c5daef5075b119f8abdb425b7ef
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2601.14123v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2601.14123v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2601.14123v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2601.14123v1#page=3

---

# Findings

- In their Natural Questions evaluation, the authors report that chunk overlap increased indexing costs without measurably improving answer quality.[^finding-1]
- The authors report that sentence and semantic chunking performed similarly up to about 5,000 tokens, while token chunking lagged on the text task.[^finding-2]
- The authors report a decline in answer quality beyond roughly 2,500 context tokens and conclude that the context budget should reflect the task.[^finding-3]
- The authors say their chunking defaults improved the robustness of client-facing retrieval-augmented generation agents in practice.[^finding-4]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 2 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The source citation identifies the reviewed arXiv revision 2601.14123v1. [Citing source 1](https://www.projectpro.io/article/agentic-rag/1185) [Citing source 2](https://www.projectpro.io/article/what-is-rag/1183).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2601.14123v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2601.14123v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2601.14123v1#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2601.14123v1#page=3).
