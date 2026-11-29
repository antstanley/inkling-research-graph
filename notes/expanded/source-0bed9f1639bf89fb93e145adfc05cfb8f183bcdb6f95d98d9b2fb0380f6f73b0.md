---
type: Research Paper
title: "MLQA: Evaluating Cross-lingual Extractive Question Answering"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1910.07475v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: bf1b9d6bcf0e1d805081776cd3fd8ff8d5973fd4e2204a7497112097d0a4c9cf
reviewed_chunks: 7
extracted_characters: 61753
source_id: source-0bed9f1639bf89fb93e145adfc05cfb8f183bcdb6f95d98d9b2fb0380f6f73b0
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1910.07475v3#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1910.07475v3#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1910.07475v3#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/1910.07475v3#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/1910.07475v3#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/1910.07475v3#page=5
  - id: finding-7
    resource: https://arxiv.org/pdf/1910.07475v3#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/1910.07475v3#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/1910.07475v3#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/1910.07475v3#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/1910.07475v3#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/1910.07475v3#page=13
  - id: finding-13
    resource: https://arxiv.org/pdf/1910.07475v3#page=14
  - id: finding-14
    resource: https://arxiv.org/pdf/1910.07475v3#page=15

---

# Findings

- The authors present MLQA as a parallel benchmark for extractive question answering in seven languages, with each instance aligned across four languages on average.[^finding-1]
- The authors report that zero-shot XLM transferred best among the models they evaluated, while every model performed worse on cross-lingual transfer than in the training language.[^finding-2]
- The authors chose four-way sentence alignment to balance language coverage with the number and diversity of available sentences.[^finding-3]
- The authors report 82% agreement among English answer annotators based on mean token F1, compared with 84% for the SQuAD v1.1 development set.[^finding-4]
- The authors report 12,738 English question-answering instances and between 5,029 and 6,006 instances per target language.[^finding-5]
- The authors report that people were the most common topic in their sample of 500 articles, accounting for 23%, followed by physical places at 19%.[^finding-6]
- The authors report that XLM performed best overall on cross-lingual transfer, but its mean exact-match score dropped by 39.8% relative to the English BERT-Large baseline.[^finding-7]
- The authors report that 49% of the cases where XLM missed an exact match involved answers that partially overlapped the reference span.[^finding-8]
- MLQA provides development data for every language. The authors used only English development data in their strict zero-shot experiments.[^finding-9]
- The authors report a drop of 8.2 mean F1 points from XLT to G-XLT and suggest that cross-lingual models may rely on more than simple word matching.[^finding-10]
- The authors report that English MLQA and SQuAD version 1.1 have very similar distributions of question words.[^finding-11]
- The authors report an average of 1.9 context paragraphs per Wikipedia article in MLQA and 43 in SQuAD, reflecting MLQA's broader coverage of topics.[^finding-12]
- The authors found that XLM performed better on answers containing named entities across all evaluated languages, with the largest difference in German.[^finding-13]
- The authors report mean G-XLT F1 scores of 53.4 for XLM and 47.2 for multilingual BERT across pairs with different question and context languages.[^finding-14]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.

The ACL bibliography prints 2019 and bare arXiv ID. Both v1 and v2 were submitted in 2019. This review covers May 2020 v3 as a verified representative. The July 2020 ACL edition is DOI 10.18653/v1/2020.acl-main.653. [Pinned arXiv record](https://arxiv.org/abs/1910.07475v3) · [Citing bibliography](https://aclanthology.org/2020.acl-main.421.pdf#page=10)

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=5).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=13).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=14).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/1910.07475v3#page=15).
