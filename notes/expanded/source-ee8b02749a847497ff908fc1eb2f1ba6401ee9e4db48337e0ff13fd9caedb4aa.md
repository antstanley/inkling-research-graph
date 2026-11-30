---
type: Research Paper
title: "HybridQA: A Dataset of Multi-Hop Question Answering over Tabular and Textual Data"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2004.07347v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: 8b0d384597a16f28c3035c333f2ff20122b7c7e7d3014df18caebd6544e0c3eb
reviewed_chunks: 5
extracted_characters: 46059
source_id: source-ee8b02749a847497ff908fc1eb2f1ba6401ee9e4db48337e0ff13fd9caedb4aa
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2004.07347v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2004.07347v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2004.07347v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2004.07347v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2004.07347v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2004.07347v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2004.07347v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2004.07347v1#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2004.07347v1#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2004.07347v1#page=12

---

# Findings

- The authors designed HybridQA questions to require evidence from both a structured Wikipedia table and its linked passages.[^finding-1]
- The authors report that both single-source baselines scored below 20 percent on exact match, while HYBRIDER scored above 50 percent.[^finding-2]
- The authors report releasing 70,153 question-answer pairs after filtering the crowd-sourced annotations.[^finding-3]
- The authors built the development and test sets by sampling equally from questions they classified as simple and hard.[^finding-4]
- HYBRIDER links questions to candidate table cells, ranks those cells, selects a cell to read, and extracts the answer from the cell or its linked passage.[^finding-5]
- The authors use answer locations to infer reasoning paths that provide weak supervision for the ranking and hop models.[^finding-6]
- The authors report that the best HYBRIDER variant reached 53.5 exact match and 61.0 F1 on the full test set. They estimate human performance at 88.2 exact match and 93.5 F1 on 500 held-out test instances.[^finding-7]
- The authors report that answer extraction had the highest error rate among the four stages they analyzed and that errors made earlier could propagate through later stages.[^finding-8]
- The authors report that table answers were distributed fairly evenly overall, with somewhat more answers in the first and last few rows.[^finding-9]
- The authors report that answers were more likely to occur near the beginning of passages, although the overall distribution was fairly smooth.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The COLING bibliography prints a bare arXiv identifier and spells the last author Wei Wang. The arXiv title page gives William Wang. Both v1 and v2 were available by the citing publication. The exact cited revision remains unresolved. This review covers arXiv v1. [Citing bibliography](https://aclanthology.org/2020.coling-main.580.pdf#page=11) [arXiv record](https://arxiv.org/abs/2004.07347v1).

**Bibliography.** The archive retains 28 entries on physical pages 10–11. The SearchQA entry continues into the right column on physical page 10. [PDF bibliography](https://arxiv.org/pdf/2004.07347v1#page=10).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=12).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2004.07347v1#page=12).
