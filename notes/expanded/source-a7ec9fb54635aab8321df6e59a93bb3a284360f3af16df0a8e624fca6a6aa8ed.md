---
type: Research Paper
title: "Beyond Pass or Fail: A Multi-dimensional Benchmark for Mobile UI Navigation"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2501.02863v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: e5544f061d294436a439ec514466ed7a13ebce157e9445574c14ff667136c4fc
reviewed_chunks: 7
extracted_characters: 65784
source_id: source-a7ec9fb54635aab8321df6e59a93bb3a284360f3af16df0a8e624fca6a6aa8ed
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2501.02863v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2501.02863v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2501.02863v1#page=2
  - id: finding-4
    resource: https://arxiv.org/pdf/2501.02863v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2501.02863v1#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2501.02863v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2501.02863v1#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2501.02863v1#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/2501.02863v1#page=8
  - id: finding-10
    resource: https://arxiv.org/pdf/2501.02863v1#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/2501.02863v1#page=10
  - id: finding-12
    resource: https://arxiv.org/pdf/2501.02863v1#page=12

---

# Findings

- SPHINX assesses goal understanding, knowledge and planning, grounding, and instruction following alongside task completion. It uses reproducible Android test environments and manually written checks to assess progress.[^finding-1]
- The authors evaluated eight models across 13 configurations and report that none completed any professional test generation task.[^finding-2]
- The authors report that the eight models performed poorly overall. They generally understood goals, but struggled to plan actions that fit the interface and to follow instructions. Vision-language models performed worse than language models in this evaluation.[^finding-3]
- The authors collected 214 reproducible in-house quality assurance tasks from one industrial app and 284 common tasks from 112 Android apps across 17 categories.[^finding-4]
- Quality assurance engineers checked that the in-house tests were reproducible on emulators. The authors report that professional test tasks averaged 11.01 steps and common tasks averaged 5.88 steps.[^finding-5]
- Tasks pair a natural-language goal with a reference trajectory that demonstrates feasibility. The benchmark represents the interface through four observation formats based on screenshots and accessibility data.[^finding-6]
- Manually written evaluators check whether key states and actions meet the task criteria. This lets different valid paths satisfy the same criteria.[^finding-7]
- The authors created 445 questions for goal understanding and 445 for knowledge of app features. The benchmark also supplies relevant knowledge to assess planning and grounding, and uses invariants to assess instruction following.[^finding-8]
- SPHINX evaluated how well eight models navigate mobile interfaces in a controlled benchmark using screen images and interface text. The authors reported a best overall success rate of 16.6% and a best average completion of 21.5%. Text inputs generally performed better than images. No model completed a test generation task, and the input comparison was limited to common tasks.[^finding-9]
- The controlled benchmark uses everyday tasks from popular apps and industry test cases used to check one popular mobile app. The authors identify how well the selected tasks and models represent broader practice as a limitation.[^finding-10]
- The authors report that all models exceeded 90% goal understanding accuracy after accounting for answer formatting, and most exceeded 95% on app knowledge probes. During navigation, repeated actions and formatting errors reduced reliability, and added planning guidance produced mixed results.[^finding-11]
- The references place the benchmark alongside prior work on industrial mobile app testing, Android interaction datasets, and multimodal user interface understanding.[^finding-12]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The title and byline identify 2501.02863v1 among the revisions available to the citing edition. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib449) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=96).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=2).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=8).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=11).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=10).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2501.02863v1#page=12).
