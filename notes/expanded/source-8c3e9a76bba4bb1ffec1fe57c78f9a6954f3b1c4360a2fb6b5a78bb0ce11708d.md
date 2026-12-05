---
type: Research Paper
title: "A Benchmark for Lease Contract Review"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2010.10386v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: ca9e2c7ea61e552ba9f6326fa862a14b3b2f0475f96e400f6a645be20aec06b7
reviewed_chunks: 4
extracted_characters: 36396
source_id: source-8c3e9a76bba4bb1ffec1fe57c78f9a6954f3b1c4360a2fb6b5a78bb0ce11708d
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2010.10386v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2010.10386v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2010.10386v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2010.10386v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2010.10386v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2010.10386v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2010.10386v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2010.10386v1#page=8

---

# Findings

- The authors introduce a benchmark for extracting entities and flagging potentially risky clauses in lease agreements. They report manually annotating 179 documents.[^finding-1]
- The authors present ALeaseBERT, a language model adapted to lease agreements, as a baseline for detecting entities and red flags.[^finding-2]
- The authors selected seventeen red flag types in consultation with real estate lawyers, prioritizing risks that commonly arise across different kinds of lease review.[^finding-3]
- The authors report narrowing their collection of leases from the SEC's EDGAR database to 400 unique agreements and annotating 179 of them.[^finding-4]
- The authors report that all 179 annotated documents contained red flags and that 123 contained annotated entities.[^finding-5]
- The authors report that ALeaseBERT achieved a mean average precision of 0.5733 for ranking lease sentences by red flag relevance, compared with 0.5227 for the base ALBERT model.[^finding-6]
- The authors estimate that retrieving 80 percent of red flags would require a reviewer to inspect about three times as many ranked entries as there are red flags in the corpus.[^finding-7]
- The authors report a weighted F1 score of 0.54 for ALeaseBERT and 0.43 for the conditional random field baseline. Both models failed to recognize lease expiration dates.[^finding-8]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 4 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2010.10386v1. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=189).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2010.10386v1#page=8).
