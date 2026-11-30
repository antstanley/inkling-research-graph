---
type: Research Paper
title: "Interpreting Context Look-ups in Transformers: Investigating Attention-MLP Interactions"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2402.15055v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 1e67800430da562c736cb63de7566b72846b8abefc0b228783f84e9abbfea8fc
reviewed_chunks: 5
extracted_characters: 47076
source_id: source-b1b9dcccc64db4cf361684bc761f0091c58fced7d6e9edd4edd9af1145725bdd
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2402.15055v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2402.15055v1#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2402.15055v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2402.15055v1#page=7
  - id: finding-5
    resource: https://arxiv.org/pdf/2402.15055v1#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2402.15055v1#page=9
  - id: finding-7
    resource: https://arxiv.org/pdf/2402.15055v1#page=14
  - id: finding-8
    resource: https://arxiv.org/pdf/2402.15055v1#page=12

---

# Findings

- The authors find that different attention heads can recognize distinct linguistic contexts and activate the same downstream neuron to help predict its associated token.[^finding-1]
- The authors report that the neurons most strongly associated with individual vocabulary tokens tend to occur in later layers of GPT-2 Large.[^finding-2]
- The authors evaluate each explanation by testing whether GPT-4 can use it alone to predict attention head activity on held-out prompts.[^finding-3]
- The authors found that some attention heads activated their associated next-token neurons only for a subset of the prompts that most strongly activated those neurons.[^finding-4]
- The authors caution that focusing on prompts that maximally activate neurons may miss subtler patterns elsewhere in their activation range.[^finding-5]
- The authors report that GPT-4 struggled to produce coherent and accurate explanations for longer prompts.[^finding-6]
- The authors show that an explanation of an attention head can predict whether it activates the associated neuron on new prompts.[^finding-7]
- The authors show a case where GPT-4 missed the repeated phrase that explained an induction head’s activity.[^finding-8]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2402.15055v1 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2405.00208v3#bib.bib287) [Citing source 2](https://arxiv.org/pdf/2405.00208v3#page=48).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=2).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=5).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=7).
[^finding-5]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=8).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=9).
[^finding-7]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=14).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2402.15055v1#page=12).
