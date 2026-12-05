---
type: Research Paper
title: "Parsimonious Morpheme Segmentation with an Application to Enriching Word Embeddings"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1908.07832v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 33d649652e6bf3dec118622a70885444d9b8def174a5e41a7ec9db36d1b0de3d
reviewed_chunks: 6
extracted_characters: 51884
source_id: source-7eaf46bad35b80e5f723cb87606cfddb6cec09e17a39beaadf38f5b29920bd6a
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1908.07832v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1908.07832v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/1908.07832v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/1908.07832v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/1908.07832v2#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/1908.07832v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/1908.07832v2#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/1908.07832v2#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/1908.07832v2#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/1908.07832v2#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/1908.07832v2#page=10
  - id: finding-12
    resource: https://arxiv.org/pdf/1908.07832v2#page=10

---

# Findings

- MorphMine is an unsupervised method that segments words hierarchically, favoring the fewest morphemes at each level so it can retain shared subwords at different scales.[^finding-1]
- The authors report that enriching word embeddings with MorphMine morphemes improved embedding quality across their evaluations and helped on a downstream language modeling task.[^finding-2]
- MorphMine uses peaks in character transition entropy to identify candidate boundaries for prefixes and suffixes.[^finding-3]
- The segmentation objective maximizes how much of a word is covered by non-overlapping morphemes and favors the fewest morphemes when coverage is equal.[^finding-4]
- MorphMine re-estimates morpheme counts after an initial segmentation so that a second pass favors morphemes selected across multiple words.[^finding-5]
- The authors adapt FastText to represent words using morphemes that MorphMine extracts at multiple levels of granularity.[^finding-6]
- The authors report that MorphMine variants achieved higher morpheme segmentation F1 scores than the baselines in English, German, and Turkish, mainly because of higher recall.[^finding-7]
- The authors report that MorphMine outperformed all tested baselines on the English rare-word similarity task, with a larger advantage for out-of-vocabulary words.[^finding-8]
- The authors report that MorphMine achieved the lowest held-out language modeling perplexity among the tested methods in English, German, and Turkish.[^finding-9]
- The authors report that morpheme mining and vocabulary segmentation runtimes grew approximately linearly with input vocabulary size.[^finding-10]
- The references cite research by Sennrich and colleagues on using subword units to translate rare words.[^finding-11]
- The references cite research by Kim and colleagues on character-aware neural language models.[^finding-12]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 1908.07832v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2206.04615v3#page=62).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=10).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1908.07832v2#page=10).
