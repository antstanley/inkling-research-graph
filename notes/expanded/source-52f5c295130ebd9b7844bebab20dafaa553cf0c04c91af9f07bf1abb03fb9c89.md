---
type: Research Paper
title: "Inception-v4, Inception-ResNet and the Impact of Residual Connections on Learning"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1602.07261v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 4bc458e2ebde1efe7bcac0f4fa7bfa49926400fe8751fc0a350947b9faeae8ee
reviewed_chunks: 4
extracted_characters: 29265
source_id: source-52f5c295130ebd9b7844bebab20dafaa553cf0c04c91af9f07bf1abb03fb9c89
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1602.07261v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1602.07261v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/1602.07261v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/1602.07261v1#page=9
  - id: finding-5
    resource: https://arxiv.org/pdf/1602.07261v1#page=9
  - id: finding-6
    resource: https://arxiv.org/pdf/1602.07261v1#page=10
  - id: finding-7
    resource: https://arxiv.org/pdf/1602.07261v1#page=12
  - id: finding-8
    resource: https://arxiv.org/pdf/1602.07261v1#page=12

---

# Findings

- The authors found that residual connections substantially accelerated training in Inception networks.[^finding-1]
- The authors reported 3.08 percent top-5 error on the ImageNet classification test set for an ensemble of three residual models and one Inception-v4 model.[^finding-2]
- The authors limited batch normalization in Inception-ResNet to fit each model replica on a single GPU, which let them use more Inception blocks.[^finding-3]
- The authors found that scaling down residual activations helped stabilize training in very wide networks.[^finding-4]
- The authors reported that excluding about 1,700 validation images made the training curves look better by about 0.3 percentage points for top-1 error and 0.15 percentage points for top-5 error.[^finding-5]
- The authors found that residual models converged faster and that final accuracy appeared to depend mainly on model size.[^finding-6]
- The references include earlier work on Inception architecture design for computer vision.[^finding-7]
- The references also cite Wang and Yeung's work on learning compact image representations for visual tracking.[^finding-8]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 4 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The source citation identifies the reviewed arXiv revision 1602.07261v1. [Citing source](https://arxiv.org/pdf/1603.05027v3#page=15).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=9).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=9).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=10).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=12).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1602.07261v1#page=12).
