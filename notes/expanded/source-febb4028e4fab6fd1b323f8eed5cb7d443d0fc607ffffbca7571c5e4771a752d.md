---
type: Research Paper
title: "Self-Paced Learning for Neural Machine Translation"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2010.04505v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: c1e9b3a7ea91b56279b40133904a786e685667b6b0307890aeda7b11c3dd25a2
reviewed_chunks: 3
extracted_characters: 25133
source_id: source-febb4028e4fab6fd1b323f8eed5cb7d443d0fc607ffffbca7571c5e4771a752d
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2010.04505v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2010.04505v2#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2010.04505v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2010.04505v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2010.04505v2#page=7

---

# Findings

- The authors tested whether weighting training examples by model confidence improves neural machine translation. Across English-to-Vietnamese, English-to-German, and Chinese-to-English benchmarks, they report better translation quality and faster convergence than Transformer and fixed-curriculum baselines. Confidence estimation adds training computation, and the evaluation covers three language pairs.[^finding-1]
- Across five independent runs, the authors report gains of 0.69 to 1.16 BLEU over the corresponding Transformer baselines across three benchmarks and two model sizes. They also report a 1.46-fold training speedup for the Base model in their convergence analysis.[^finding-2]
- The authors report that stronger confidence weighting accelerated early learning but slightly reduced final performance beyond the selected setting. Confidence estimation added computation per training step, and the detailed convergence and bucketing analyses used the English-to-German development set.[^finding-3]
- The authors acknowledge research funding and report that part of the work used university research computing facilities.[^finding-4]
- The bibliography situates the study in prior work on curriculum learning, translation quality estimation, and model uncertainty.[^finding-5]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 3 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2010.04505v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2312.00678v2#page=34).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2010.04505v2#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.04505v2#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.04505v2#page=3).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.04505v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.04505v2#page=7).
