---
type: Research Paper
title: "On the Similarity of Circuits across Languages: a Case Study on the Subject-verb Agreement Task"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2410.06496v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 5c1c5051998bf95d79f421b28102fdc70791d92608ac6192626b10030e3f5059
reviewed_chunks: 5
extracted_characters: 41840
source_id: source-c8f7cd8fdd9d7747ed2adfdc8cc0e3f728c5a4be501cdd84fc663f11f1d504bf
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2410.06496v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2410.06496v1#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2410.06496v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2410.06496v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2410.06496v1#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2410.06496v1#page=11
  - id: finding-7
    resource: https://arxiv.org/pdf/2410.06496v1#page=14

---

# Findings

- The authors report that Gemma 2B uses a similar circuit for subject-verb agreement in English and Spanish. A key attention head writes a grammatical number signal that a small set of downstream neurons reads.[^finding-1]
- The authors report that a grammatical number signal identified in English could shift Gemma 2B's Spanish verb predictions from singular to plural and from plural to singular.[^finding-2]
- The authors found similar subject-verb agreement circuits in Gemma 7B and Gemma 2 2B, with a key attention head encoding grammatical number in each model.[^finding-3]
- The authors limit their conclusions to Gemma models and to English and Spanish. Whether the same agreement mechanism appears in other model families or more linguistically distant languages remains open.[^finding-4]
- The references cite work by Lakretz and colleagues on how units associated with grammatical number and syntax emerge in LSTM language models.[^finding-5]
- The authors report that neuron 1138 in MLP17 activates only for sentences with plural subjects and promotes plural verb forms in several non-English languages.[^finding-6]
- In their English and Spanish analyses of Gemma 7B, the authors report that a prominent attention head encodes grammatical subject number along one principal component, echoing a pattern they observed in Gemma 2B.[^finding-7]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2410.06496v1. [Citing source 1](https://arxiv.org/html/2405.00208v3#bib.bib124) [Citing source 2](https://arxiv.org/pdf/2405.00208v3#page=39).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2410.06496v1#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2410.06496v1#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2410.06496v1#page=5).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2410.06496v1#page=6).
[^finding-5]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2410.06496v1#page=8).
[^finding-6]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2410.06496v1#page=11).
[^finding-7]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2410.06496v1#page=14).
