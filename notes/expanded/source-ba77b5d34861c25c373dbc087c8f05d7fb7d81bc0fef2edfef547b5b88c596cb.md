---
type: Research Paper
title: "ScribeAgent: Towards Specialized Web Agents Using Production-Scale Workflow Data"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2411.15004v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: f671533661ed89a2f7a660bc78aeaeedfc9f171ce3ca71b39ca40d754293adb2
reviewed_chunks: 9
extracted_characters: 84562
source_id: source-ba77b5d34861c25c373dbc087c8f05d7fb7d81bc0fef2edfef547b5b88c596cb
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2411.15004v2#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2411.15004v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2411.15004v2#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2411.15004v2#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2411.15004v2#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2411.15004v2#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2411.15004v2#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2411.15004v2#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2411.15004v2#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2411.15004v2#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/2411.15004v2#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2411.15004v2#page=13
  - id: finding-13
    resource: https://arxiv.org/pdf/2411.15004v2#page=17
  - id: finding-14
    resource: https://arxiv.org/pdf/2411.15004v2#page=20
  - id: finding-15
    resource: https://arxiv.org/pdf/2411.15004v2#page=22
  - id: finding-16
    resource: https://arxiv.org/pdf/2411.15004v2#page=22

---

# Findings

- The authors fine-tuned open-source language models for web navigation research using more than 6 billion tokens from workflows spanning over 250 domains.[^finding-1]
- On the WebArena benchmark, the authors report task success rates of 51.3% for ScribeAgent-Small and 53% for ScribeAgent-Large, compared with the previous best of 45.7%.[^finding-2]
- The authors report that the anonymized research dataset averaged 11 steps per workflow and contained about 6 billion training tokens.[^finding-3]
- The authors used text inputs for ScribeAgent and left comparison with screenshot-based agents outside the evaluation.[^finding-4]
- The authors report that specialized fine-tuning improved exact-match accuracy for every model evaluated. Qwen2.5 32B rose from 10.02% to 32.98% after training on 1 billion workflow tokens.[^finding-5]
- The authors report that increasing the context window from 32,000 to 65,000 tokens improved overall exact match while reducing exact match on cases where the correct target was present. Inference took about four times as long.[^finding-6]
- On a held-out set of 1,200 workflows, the authors report exact-match scores of 34.96% for ScribeAgent-Small and 37.67% for ScribeAgent-Large, compared with 15.24% for GPT-4o.[^finding-7]
- The authors report that ScribeAgent-Large led the Mind2Web direct-generation baselines on step success across all three test sets, with rates from 32.5% to 37.3%. Its full-task success rate was zero on all three.[^finding-8]
- The authors report an average 8% increase in task success rate and element accuracy after refining Mind2Web scoring to recognize more functionally equivalent elements.[^finding-9]
- In the simulated WebArena benchmark, the authors report a 51.3% task success rate for ScribeAgent-Small with GPT-4o and 34.2% for GPT-4o alone in the same evaluation pipeline.[^finding-10]
- The authors propose extending ScribeAgent to support multimodal and multilingual inputs so it can handle a wider range of linguistic and visual contexts.[^finding-11]
- The references include WorkArena, a study of how well web agents perform common knowledge work tasks.[^finding-12]
- The authors compare three tokenizers and report that greater reductions in content length generally come with higher false positive rates.[^finding-13]
- The authors report that revised Mind2Web scoring raised direct-generation task success for ScribeAgent-Large across all three evaluation splits. The cross-website score rose from 0% to 11.8%.[^finding-14]
- In the WebArena benchmark, the authors used GPT-4o to assess whether tasks were complete and to return answers for completed information-seeking tasks.[^finding-15]
- The authors collected full webpage DOMs for training and identified a difference between that representation and the portion of a page visible in a browser viewport.[^finding-16]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2411.15004v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib285) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=92).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=11).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=12).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=13).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=17).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=20).
[^finding-15]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=22).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2411.15004v2#page=22).
