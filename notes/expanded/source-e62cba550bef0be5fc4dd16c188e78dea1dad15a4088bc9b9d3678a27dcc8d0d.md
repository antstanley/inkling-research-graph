---
type: Research Paper
title: "Android in the Zoo: Chain-of-Action-Thought for GUI Agents"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2403.02713v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 7d0b9647889d95e08ffd0b02263b5adbfe96f3b0d2caa0efd0df17e0d5d89e54
reviewed_chunks: 7
extracted_characters: 61743
source_id: source-e62cba550bef0be5fc4dd16c188e78dea1dad15a4088bc9b9d3678a27dcc8d0d
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2403.02713v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2403.02713v2#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2403.02713v2#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2403.02713v2#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2403.02713v2#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2403.02713v2#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2403.02713v2#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2403.02713v2#page=12
  - id: finding-9
    resource: https://arxiv.org/pdf/2403.02713v2#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2403.02713v2#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2403.02713v2#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2403.02713v2#page=14
  - id: finding-13
    resource: https://arxiv.org/pdf/2403.02713v2#page=14

---

# Findings

- The authors used the Android-In-The-Zoo benchmark of 18,643 annotated screen-action pairs to test whether Chain-of-Action-Thought improves smartphone GUI action prediction. They report zero-shot accuracies of 52.4, 54.5, and 73.5 percent across three models, exceeding both comparison methods for each model. A fine-tuned 1-billion-parameter model performed on par with CogAgent-Chat-18B.[^finding-1]
- In a preliminary comparison on 50 randomly sampled Android in the Wild episodes, the authors report that Chain-of-Action-Thought outperformed Chain-of-Action and Chain-of-Thought on action prediction. GPT-4V performed best among the three models tested.[^finding-2]
- The authors constructed Android-In-The-Zoo from manually verified Android in the Wild episodes to provide richer semantic annotations for smaller models. They report 1,998 training episodes and 506 test episodes, with all single-step tasks assigned to training.[^finding-3]
- On Android-In-The-Zoo, the authors report that adding Chain-of-Action-Thought raised zero-shot CogAgent action matching from 44.52% to 53.28% and goal progress from 13.82% to 17.13%.[^finding-4]
- In the Android-In-The-Zoo fine-tuning evaluation, the authors report that adding Chain-of-Action-Thought raised AUTO-UI action matching from 34.46% to 47.69% and goal progress from 6.59% to 14.51%.[^finding-5]
- The study aimed to improve multimodal agents' Android interface navigation. The authors report that Chain-of-Action-Thought helped two agents adapt to interface tasks more effectively and quickly on Android-In-The-Zoo.[^finding-6]
- The authors state that Android-In-The-Zoo was derived from the open-source Android in the Wild dataset, which permits academic use. They report screening the sampled episodes for real personal information during data collection.[^finding-7]
- The authors describe a screenshot interpretation task that asks a model to summarize a mobile screen’s main content and function, including prominent icons or apps.[^finding-8]
- The references identify Android in the Wild as a large dataset for studying Android device control. This excerpt gives no aggregate results.[^finding-9]
- The authors examined the original AITW dataset and found nearly identical instruction distributions across the training, validation, and test splits. They resampled tasks to reduce the risk of data leakage.[^finding-10]
- The authors combined model-generated semantic annotations with human verification. They report that ten annotators checked whether sampled episodes completed their assigned tasks.[^finding-11]
- The authors compared three prompting methods on a GUI action prediction benchmark. They report that GPT-4V with CoAT and textual screen labels achieved the highest overall accuracy, at 71.72 percent.[^finding-12]
- In the baseline comparison, the authors report that Auto-UI with CoAT, fine-tuned on AITZ, achieved slightly higher goal progress than CogAgent-Chat-18B.[^finding-13]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2403.02713v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib160) [Citing source 2](https://arxiv.org/html/2411.18279v12#bib.bib298) [Citing source 3](https://arxiv.org/pdf/2411.18279v12#page=89).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=5).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=7).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=9).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=12).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=10).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=12).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=14).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2403.02713v2#page=14).
