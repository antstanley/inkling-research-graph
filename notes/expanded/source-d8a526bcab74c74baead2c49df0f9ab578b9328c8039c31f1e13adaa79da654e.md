---
type: Research Paper
title: "Patient Knowledge Distillation for BERT Model Compression"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1908.09355v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 31222dec4de625c55ec8741edebdbce1d8a948903493451dc860ed94a6fcc7fe
reviewed_chunks: 5
extracted_characters: 38166
source_id: source-d8a526bcab74c74baead2c49df0f9ab578b9328c8039c31f1e13adaa79da654e
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1908.09355v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1908.09355v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1908.09355v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/1908.09355v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/1908.09355v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/1908.09355v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/1908.09355v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/1908.09355v1#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/1908.09355v1#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/1908.09355v1#page=10

---

# Findings

- The authors propose Patient Knowledge Distillation to compress BERT by training a smaller student model with information from intermediate layers of the teacher.[^finding-1]
- Across seven datasets covering four language tasks, the authors report improved performance over standard distillation, along with more efficient training and reduced storage.[^finding-2]
- The authors describe a baseline that trains the student on ground-truth labels and the teacher’s soft predictions. Patient Knowledge Distillation also uses representations from intermediate teacher layers.[^finding-3]
- The authors evaluate the method on sentiment classification, paraphrase matching, natural language inference, and machine reading comprehension.[^finding-4]
- The authors report that Patient-KD-Skip outperformed direct fine-tuning and standard distillation on most GLUE tasks, with MRPC as the main exception.[^finding-5]
- In their inference benchmark, the authors report that the six-layer model ran 1.94 times as fast as the twelve-layer model and the three-layer model ran 3.73 times as fast.[^finding-6]
- The authors report mixed results when switching from a twelve-layer teacher to a twenty-four-layer teacher while keeping the six-layer student architecture fixed.[^finding-7]
- The authors report that Patient-KD-Skip improved the six-layer student built from BERT-Large on most tasks compared with standard distillation.[^finding-8]
- Zhilin Yang and colleagues list XLNet in a 2019 preprint on generalized autoregressive pretraining for language understanding.[^finding-9]
- Chenguang Zhu and colleagues describe SDNet as an attention-based deep network for conversational question answering.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 1908.09355v1. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=41).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1908.09355v1#page=10).
