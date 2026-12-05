---
type: Research Paper
title: "Modeling Semantic Plausibility by Injecting World Knowledge"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://aclanthology.org/N18-2049.pdf
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 7071f8dd79b621fb465021592d3de47dc2ff5a56ed658b0ba2cb4c48c02c0e1d
reviewed_chunks: 3
extracted_characters: 22752
source_id: source-67ce44ddaddffa912badca0f91bf56c14f6ad9da35bbcd9c41518e2a0695daea
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://aclanthology.org/N18-2049.pdf#page=1
  - id: finding-2
    resource: https://aclanthology.org/N18-2049.pdf#page=2
  - id: finding-3
    resource: https://aclanthology.org/N18-2049.pdf#page=4
  - id: finding-4
    resource: https://aclanthology.org/N18-2049.pdf#page=5
  - id: finding-5
    resource: https://aclanthology.org/N18-2049.pdf#page=5
  - id: finding-6
    resource: https://aclanthology.org/N18-2049.pdf#page=5

---

# Findings

- The authors distinguish physical plausibility from typicality. An event can be physically possible even when examples rarely appear in text.[^finding-1]
- The authors report retaining 3,062 subject–verb–object triples, with equal numbers of plausible and implausible events.[^finding-2]
- The authors report 76 percent accuracy when the neural classifier used fully annotated world knowledge features, compared with 68 percent when it used word embeddings alone.[^finding-3]
- The authors attribute 32 percent of the frequently misclassified cases shared by all models to sparse data and 68 percent to missing, highly specific physical attributes.[^finding-4]
- The authors conclude that propagating features from a small set of labeled examples can approach the performance achieved with full annotation.[^finding-5]
- The authors identify weight and rigidity as properties that are hard to learn from images alone and highlight the value of direct annotation for such properties.[^finding-6]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 3 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The verified citing bibliography gives the title and exact publication DOI. The digest binds this review to the listed publisher PDF. [Citing bibliography](https://arxiv.org/pdf/2310.19736v3#page=103) [Publication DOI](https://doi.org/10.18653/v1/n18-2049).

**Bibliography.** The archive retains 18 entries on physical pages 5–6. The Bagherinezhad et al. reference crosses physical pages 5–6. [PDF bibliography](https://aclanthology.org/N18-2049.pdf#page=5).

[^finding-1]: [Chunk 1 supporting passage](https://aclanthology.org/N18-2049.pdf#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://aclanthology.org/N18-2049.pdf#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://aclanthology.org/N18-2049.pdf#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://aclanthology.org/N18-2049.pdf#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://aclanthology.org/N18-2049.pdf#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://aclanthology.org/N18-2049.pdf#page=5).
