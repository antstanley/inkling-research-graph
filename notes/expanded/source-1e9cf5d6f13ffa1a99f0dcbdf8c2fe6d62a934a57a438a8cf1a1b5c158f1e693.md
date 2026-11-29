---
type: Research Paper
title: "Mini-GPTs: Efficient Large Language Models through Contextual Pruning"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2312.12682v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 4fa1adb98ff221cb6639ff7d81eeb2b9da95df3b518cc2918eeca219fa580e59
reviewed_chunks: 2
extracted_characters: 15143
source_id: source-1e9cf5d6f13ffa1a99f0dcbdf8c2fe6d62a934a57a438a8cf1a1b5c158f1e693
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2312.12682v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2312.12682v1#page=5
  - id: finding-3
    resource: https://arxiv.org/pdf/2312.12682v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2312.12682v1#page=6

---

# Findings

- The authors used contextual pruning to build smaller language models tailored to domains such as law, medicine, and economics.[^finding-1]
- The authors report that the medical Phi-1.5 model retained 90.134% of its original size and that its perplexity fell from 4.640 to 2.722 after pruning and fine-tuning.[^finding-2]
- The authors report mixed results on multiple-choice questions after pruning and fine-tuning. Phi-1.5 rose from 36% to 38% on translation and fell from 33% to 25% on medical questions.[^finding-3]
- With more aggressive pruning, the authors report reducing the medical Phi-1.5 model's size by 41.884% and recovering its baseline perplexity after fine-tuning. Multiple-choice accuracy fell in most model and domain combinations.[^finding-4]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 2 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2312.12682v1. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=41).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.12682v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.12682v1#page=5).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.12682v1#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.12682v1#page=6).
