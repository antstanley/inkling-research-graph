---
type: Research Paper
title: "Larger-Context Language Modelling with Recurrent Neural Network"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1511.03729v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 7c29de4946e7cc853569409ba4d4a4a61da09ca0ead6f00291015cf6e6e443ce
reviewed_chunks: 5
extracted_characters: 44807
source_id: source-da9bf8c148df4bfc6fe1b1a79f65633fac9622eed96f3af5b6a09c2ca110cf4f
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1511.03729v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1511.03729v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1511.03729v2#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/1511.03729v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/1511.03729v2#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/1511.03729v2#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/1511.03729v2#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/1511.03729v2#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/1511.03729v2#page=13
  - id: finding-10
    resource: https://arxiv.org/pdf/1511.03729v2#page=13

---

# Findings

- The authors report that incorporating preceding sentences into a recurrent language model reduced perplexity on IMDB, BBC, and Penn TreeBank.[^finding-1]
- The authors report that late fusion outperformed early fusion when incorporating context from preceding sentences.[^finding-2]
- The authors describe a context representation that preserves the order of preceding sentences by representing each sentence separately as a bag of words.[^finding-3]
- The proposed late fusion architecture keeps dependencies within the current sentence in the memory cell and incorporates preceding context when computing the output.[^finding-4]
- The authors explain that their model uses sentence boundaries explicitly, which could simplify integration with sentence-level machine translation and speech recognition.[^finding-5]
- The authors describe six model configurations that vary context representation, attention, and fusion, with a context-free recurrent language model as a baseline.[^finding-6]
- The authors report that a sequence of bag-of-words representations combined with attention and late fusion performed best across the three corpora.[^finding-7]
- The authors report that adding more context improved predictability most for nouns and adjectives, followed by verbs.[^finding-8]
- The bibliography cites work by Kalchbrenner and Blunsom on recurrent models for machine translation.[^finding-9]
- The bibliography cites Mikolov and colleagues’ work on learning longer memory in recurrent neural networks.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The source citation identifies the arXiv family 1511.03729. The review covers v2 as a representative. [Citing source 1](https://arxiv.org/pdf/1602.02410v1#page=11) [Citing source 2](https://arxiv.org/pdf/1602.02410v2#page=11).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=13).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1511.03729v2#page=13).
