---
type: Research Paper
title: "Recurrent Highway Networks"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1607.03474v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: b0951cee64c9126945964e45177ddb6ccd5aae39f3acc9ab2ad28e820cc9c0ae
reviewed_chunks: 4
extracted_characters: 31763
source_id: source-304fdf2b0586d0acabd1883bcebb54949cb5f1f8caed5f1015afb41eb022dd32
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1607.03474v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/1607.03474v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/1607.03474v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/1607.03474v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/1607.03474v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/1607.03474v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/1607.03474v1#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/1607.03474v1#page=10

---

# Findings

- The authors use Geršgorin’s circle theorem to explain how recurrent weights affect the distribution of Jacobian eigenvalues and how that distribution relates to vanishing and exploding gradients.[^finding-1]
- The authors propose Recurrent Highway Networks to allow deeper transformations within each time step while preserving the ability to train through backpropagation.[^finding-2]
- Recurrent Highway Networks place multiple Highway layers inside a recurrent state transition. Their gates regulate how much of the previous representation is carried forward and how much is transformed.[^finding-3]
- On the JSB Chorales dataset, the authors report that increasing recurrence depth left Recurrent Highway Networks easy to optimize while making both Deep Transition RNN variants harder to optimize.[^finding-4]
- On the final 5 MB of the Hutter Wikipedia dataset, the authors report 1.42 bits per character with 8 million parameters for the Recurrent Highway Network and 1.47 with 16.8 million parameters for the Grid LSTM.[^finding-5]
- With 10 million parameters held fixed on Penn Treebank, the authors report that test perplexity fell from 136.6 to 124.6 as recurrence depth increased from one to three.[^finding-6]
- The authors report recording 60 optimization runs for each architecture and recurrence depth in their comparison of Recurrent Highway Networks and two Deep Transition RNN variants.[^finding-7]
- For the Wikipedia benchmark, the authors describe a network with five stacked layers in the recurrent transition, 864 units, and eight million parameters.[^finding-8]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 4 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The source citation identifies the arXiv family 1607.03474. The review covers v1 as a representative. [Citing source 1](https://arxiv.org/pdf/1609.01704v1#page=15) [Citing source 2](https://arxiv.org/pdf/1609.01704v7#page=13) [Citing source 3](https://arxiv.org/pdf/1609.07843v1#page=10).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1607.03474v1#page=10).
