---
type: Research Paper
title: "Marathon: A Race Through the Realm of Long Context with Large Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2312.09542v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 4b5a8406902aecb01790fe6af96157e11a48d9eb7e2c882b5820e063df7a0690
reviewed_chunks: 5
extracted_characters: 39789
source_id: source-c29edb3fd2eb54e034a2d131b8ebec2b3ccdff3a8523f27d321f8edd756ab601
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2312.09542v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2312.09542v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2312.09542v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2312.09542v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2312.09542v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2312.09542v1#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2312.09542v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2312.09542v1#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/2312.09542v1#page=11
  - id: finding-10
    resource: https://arxiv.org/pdf/2312.09542v1#page=14

---

# Findings

- The authors introduce Marathon, a multiple-choice benchmark for evaluating how well large language models understand and reason over long passages.[^finding-1]
- The authors report that some context compression methods improved comprehension in certain cases.[^finding-2]
- The authors report that Marathon contains 1,530 samples across six tasks. Every sample is a multiple-choice question, and the authors manually checked the answer options.[^finding-3]
- The Timeline Reorder task tests whether models can put events in chronological order when those events are scattered throughout a long passage.[^finding-4]
- The authors report that both embedding retrieval methods outperformed LongLLMLingua compression overall. Timeline reordering and computation remained difficult across the evaluated models.[^finding-5]
- The authors report that Longchat produced valid JSON in 92.29 percent of baseline responses, compared with 38.95 percent for Yi.[^finding-6]
- The authors propose community-maintained online benchmarks with regularly refreshed tasks and formats because static evaluation data can enter model training and compromise later results.[^finding-7]
- The authors suggest that future long-context evaluations should test how well models answer questions using files supplied by users.[^finding-8]
- The authors present model accuracy across six tasks, including comprehension and reasoning, timeline reordering, and passage retrieval.[^finding-9]
- The authors show a sample multiple-choice prompt and note that they shortened its context for display.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.

BABILong gives the 2023 Marathon title, a shortened byline, and bare ID. This review covers v1 as a representative. [Pinned arXiv record](https://arxiv.org/abs/2312.09542v1) · [Citing bibliography](https://www.proceedings.com/content/079/079017-3381open.pdf#page=15)

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=11).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.09542v1#page=14).
