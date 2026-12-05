---
type: Research Paper
title: "Cloudy with high chance of DBMS: A 10-year prediction for Enterprise-Grade ML"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1909.00084v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 56c79d45be351d7abf6781e5c23eb9494c1ce8503ee5251343f0c86234ff4011
reviewed_chunks: 5
extracted_characters: 45050
source_id: source-f67dff368e12b48c60f7f267ee243ae8c33d8aed778fbffe2b0a3f9fe16c232d
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1909.00084v2#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/1909.00084v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1909.00084v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/1909.00084v2#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/1909.00084v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/1909.00084v2#page=5
  - id: finding-7
    resource: https://arxiv.org/pdf/1909.00084v2#page=6
  - id: finding-8
    resource: https://arxiv.org/pdf/1909.00084v2#page=6
  - id: finding-9
    resource: https://arxiv.org/pdf/1909.00084v2#page=8
  - id: finding-10
    resource: https://arxiv.org/pdf/1909.00084v2#page=8

---

# Findings

- The authors envision enterprises training models in public or private clouds and extending database query engines to score models where the data resides.[^finding-1]
- The authors argue that governance should cover training data, deployed models, and the decisions they inform. Tracking provenance across those stages can support audits and help explain model behavior.[^finding-2]
- The authors report that their early experiments with in-database model scoring showed speedups of 5 to 24 times over standalone systems.[^finding-3]
- From conversations with enterprises, the authors found that smaller teams with domain expertise need platforms with built-in support for auditing, security, privacy, and fairness.[^finding-4]
- The authors report that integrating ONNX Runtime with SQL Server sped up inference by up to 5.5 times over standalone ONNX Runtime. Their combined optimizations yielded speedups of up to 24 times.[^finding-5]
- The authors describe how business policies can override a model's recommendations when they exceed user-specified resource limits. Recording decisions and system state helps teams explain the resulting actions.[^finding-6]
- The authors explain that tracking provenance across SQL and Python can reveal when a training label is mistakenly used as an input and help identify which models a change to source data will affect.[^finding-7]
- The authors report that their Python provenance module identified 95 percent of models and 61 percent of training datasets in 49 Kaggle scripts. It identified all models and training datasets in 37 internal Microsoft scripts.[^finding-8]
- The bibliography cites research on extending relational query processing to support machine learning inference.[^finding-9]
- The bibliography includes a paper that presents an intermediate representation for optimizing machine learning pipelines.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 1909.00084v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=162).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=5).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=6).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=6).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=8).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1909.00084v2#page=8).
