---
type: Research Paper
title: "Context-Aware Legal Citation Recommendation using Deep Learning"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2106.10776v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: dc19b07f23dc0e521188ee826bc8b4fc5eff64251dee196ad097fdbd0a0ec2d9
reviewed_chunks: 7
extracted_characters: 62784
source_id: source-adb53f9c2eadd58c4ad9a3eab97cfbcfddbbd760eff7412ab16b3144e4ab1183
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2106.10776v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2106.10776v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2106.10776v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2106.10776v1#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2106.10776v1#page=4
  - id: finding-6
    resource: https://arxiv.org/pdf/2106.10776v1#page=4
  - id: finding-7
    resource: https://arxiv.org/pdf/2106.10776v1#page=5
  - id: finding-8
    resource: https://arxiv.org/pdf/2106.10776v1#page=6
  - id: finding-9
    resource: https://arxiv.org/pdf/2106.10776v1#page=7
  - id: finding-10
    resource: https://arxiv.org/pdf/2106.10776v1#page=7
  - id: finding-11
    resource: https://arxiv.org/pdf/2106.10776v1#page=9
  - id: finding-12
    resource: https://arxiv.org/pdf/2106.10776v1#page=9
  - id: finding-13
    resource: https://arxiv.org/pdf/2106.10776v1#page=10

---

# Findings

- The authors find that using the text near a citation improves legal citation recommendations.[^finding-1]
- The authors report that RoBERTa predicts citations with stable performance across time and citation classes.[^finding-2]
- The authors focus on 324,309 Board of Veterans’ Appeals decisions that address a single issue and have complete metadata.[^finding-3]
- The authors report that normalized vocabulary entries cover about 98.5 percent of citations.[^finding-4]
- The authors compare predicting the next citation from citations already in a draft with predicting it from the text of the section being written.[^finding-5]
- The authors evaluate how often the correct next citation appears among the top one, five, or twenty predictions.[^finding-6]
- The text similarity model recommends citations by comparing the draft passage with passages previously associated with each citation.[^finding-7]
- The authors note that predicting only the first citation in a forecast window underrepresents citations that usually appear later in a sequence.[^finding-8]
- Using text alone, the authors report that BiLSTM and RoBERTa ranked the correct legal citation first roughly 65 to 66 percent of the time and placed it among their top five suggestions roughly 81 to 83 percent of the time.[^finding-9]
- The authors report that extra context helped more when the target citation was farther away. Adding metadata to the neural models improved performance only slightly, with gains mostly within two standard errors.[^finding-10]
- The authors report that about 1,200 of the 2,037 distinct citations in one test pass were correctly predicted at least once as the top suggestion. That count rose to about 1,700 when the top 20 suggestions were considered.[^finding-11]
- The authors report that top-ranked recall fell from 78.7 percent for citations nearest the start of the forecast window to 42.1 percent for those farthest away.[^finding-12]
- The references include work on using citation context for information retrieval and on automatically labeling relationships in legal citation graphs.[^finding-13]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2106.10776v1. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=182).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=4).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=4).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=5).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=6).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=7).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=7).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=9).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=9).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2106.10776v1#page=10).
