---
type: Research Paper
title: "Using Transformers to Provide Teachers with Personalized Feedback on their Classroom Discourse: The TalkMoves Application"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2105.07949v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: b4d0831c2ae3e0d191128dbb1d89fc5a9daffe599dfae0a7d6e62c6b258e6feb
reviewed_chunks: 4
extracted_characters: 34545
source_id: source-c4c96c0ab0c379e3ddd89a80af13030985cfdeac13a9c3dc7a7e84ffce5ba194
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2105.07949v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2105.07949v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2105.07949v1#page=2
  - id: finding-4
    resource: https://arxiv.org/pdf/2105.07949v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2105.07949v1#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2105.07949v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2105.07949v1#page=7

---

# Findings

- TalkMoves uses automatic speech recognition and language models to give mathematics teachers feedback on classroom discourse. The model classifies each teacher sentence as one of six talk moves or as having no talk move.[^finding-1]
- The authors report an F1 score of 79.3% for their best transformer model, compared with up to 65% for their earlier bidirectional LSTM model.[^finding-2]
- The authors report 176,757 sentences, comprising 115,418 teacher sentences and 61,339 student sentences. Cohen’s kappa exceeded 0.90 for every talk move at both annotation checks.[^finding-3]
- The authors used an 80% training, 10% validation, and 10% test split, with stratified validation and test sets. They measured test performance using F1 across the six talk moves, excluding the None label, and Matthews correlation coefficient. RoBERTa Large led with 79.33% F1 and 0.7779 MCC. The deployed DistilRoBERTa Base scored 77.90% F1 and 0.7641 MCC.[^finding-4]
- The dashboard shows counts for each talk move and overall, shares by category, category counts by lesson quarter, teacher and student talk shares, and percentages for one-word student responses and teacher sentences followed by at least three seconds of wait time. The authors report that 21 teachers each recorded 3 to 15 lessons, reviewed feedback, and took part in surveys and interviews.[^finding-5]
- The authors report that the three lowest talk-move F1 scores were 75% for keeping everyone together, 73% for getting students to relate, and 69% for revoicing. They also found that automatic speech recognition substantially underestimated student talk, which affects the dashboard’s talk-share estimates.[^finding-6]
- The references cite related work on automated teacher discourse feedback, talk-move detection in mathematics lessons, and how classroom observation inter-rater reliability is measured and reported.[^finding-7]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 4 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2105.07949v1. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=206).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2105.07949v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2105.07949v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2105.07949v1#page=2).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2105.07949v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2105.07949v1#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2105.07949v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2105.07949v1#page=7).
