---
type: Research Paper
title: "Information-Theoretic Probing with Minimum Description Length"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2003.12298v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 4cabe3217d528cd8e6ddfbc52b3505eb424a49d228ecfebf23dcd751a11fc110
reviewed_chunks: 6
extracted_characters: 52595
source_id: source-db3f189f4eb39f36b5d12cec08bd1d7523ad970adae5655fefdf161bf82b097f
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2003.12298v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2003.12298v1#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2003.12298v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2003.12298v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2003.12298v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2003.12298v1#page=10
  - id: finding-7
    resource: https://arxiv.org/pdf/2003.12298v1#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2003.12298v1#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2003.12298v1#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2003.12298v1#page=13
  - id: finding-11
    resource: https://arxiv.org/pdf/2003.12298v1#page=13

---

# Findings

- The authors propose measuring how many bits are needed to encode linguistic labels given model representations. The total codelength reflects both how well the probe predicts the labels and the cost of conveying the probe.[^finding-1]
- The authors describe online codelength as a measure that rewards probes for learning from small samples and relates to the area under the learning curve.[^finding-2]
- The authors report that codelength was stable across ten probe settings in their control task experiments.[^finding-3]
- For ELMo's embedding layer, the authors report that the randomized control task reached 96.3 percent accuracy and required 302 kilobits under online coding. The linguistic task reached 93.7 percent accuracy and required 173 kilobits.[^finding-4]
- Across ten probe settings for the embedding layer, the authors report that minimum description length consistently favored the linguistic task, while accuracy favored the randomized control in eight settings.[^finding-5]
- Across most tasks, the authors report that codelengths differed by about a factor of two between lexical embeddings and contextual representations. Even randomly initialized contextual layers yielded shorter codes than lexical embeddings.[^finding-6]
- The authors report that the two randomly initialized contextual layers had identical description lengths on every task.[^finding-7]
- The authors argue that minimum description length captures both probe quality and the effort required to achieve it.[^finding-8]
- The authors report that minimum description length probing yields more informative and stable results than standard probing.[^finding-9]
- The authors report accuracy and code lengths for paired linguistic and control tasks, with code lengths measured in kilobits.[^finding-10]
- The authors report the pruned architecture of a variational probe trained for named entity recognition.[^finding-11]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2003.12298v1. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=208).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=2).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=5).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=7).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=10).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=10).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=10).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=13).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2003.12298v1#page=13).
