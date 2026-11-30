---
type: Research Paper
title: "Octo-planner: On-device Language Model for Planner-Action Agents"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2406.18082v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 7a96ac893934e8f0b9f3c72424a39be10c8281fb5da4171e5b93c980da7f9165
reviewed_chunks: 7
extracted_characters: 60993
source_id: source-ee46ebdc100faace857eda74ab481a5a5cc7681536c4cf93c5a91288f46c7ffb
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2406.18082v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2406.18082v1#page=6
  - id: finding-3
    resource: https://arxiv.org/pdf/2406.18082v1#page=7
  - id: finding-4
    resource: https://arxiv.org/pdf/2406.18082v1#page=8
  - id: finding-5
    resource: https://arxiv.org/pdf/2406.18082v1#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2406.18082v1#page=11
  - id: finding-7
    resource: https://arxiv.org/pdf/2406.18082v1#page=13
  - id: finding-8
    resource: https://arxiv.org/pdf/2406.18082v1#page=14
  - id: finding-9
    resource: https://arxiv.org/pdf/2406.18082v1#page=14
  - id: finding-10
    resource: https://arxiv.org/pdf/2406.18082v1#page=16
  - id: finding-11
    resource: https://arxiv.org/pdf/2406.18082v1#page=18

---

# Findings

- The authors developed Octo-planner to make task planning practical on resource-constrained devices. Their framework separates planning from action execution, and the authors report 97% planning success in their in-domain test environment.[^finding-1]
- The authors evaluated on-device planning with a benchmark that began with 1,000 GPT-4-generated examples. They checked whether plans used available functions in the correct order and manually verified a subset through end-to-end testing.[^finding-2]
- The authors report 98.1% benchmark accuracy for full fine-tuning. The two LoRA configurations reached 85.1% and 72.9%.[^finding-3]
- The authors evaluated whether merged LoRA adapters could support planning across multiple function domains using a synthetic benchmark. They report 85.1% accuracy for one domain and 82.2%, 78.9%, and 69.7% for two, three, and four domains, respectively.[^finding-4]
- After full fine-tuning, the authors report benchmark accuracies of 85.6% for Gemma 2b, 99.7% for Gemma 7b, and 98.1% for Phi-3 Mini. In the training-size comparison, they report 78.1% accuracy with 100 examples and 98.1% with 1,000.[^finding-5]
- This passage consists of names from a bibliography entry and provides no research objective, test environment, or aggregate results.[^finding-6]
- The bibliography cites a 2024 report describing Gemini as a family of multimodal models.[^finding-7]
- The bibliography cites TravelPlanner, a benchmark designed to evaluate language agents on travel planning.[^finding-8]
- The bibliography cites OSWorld, which evaluates multimodal agents on open-ended tasks in computer environments.[^finding-9]
- The appendix illustrates how functions for everyday assistant tasks are described, including news retrieval and weather forecasts.[^finding-10]
- The appendix also documents device functions for timers and calendar events.[^finding-11]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2406.18082v1 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib361) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=94).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=6).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=7).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=8).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=8).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=11).
[^finding-7]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=13).
[^finding-8]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=14).
[^finding-9]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=14).
[^finding-10]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=16).
[^finding-11]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2406.18082v1#page=18).
