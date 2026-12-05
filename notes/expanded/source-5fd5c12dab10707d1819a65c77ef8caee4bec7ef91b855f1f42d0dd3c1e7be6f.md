---
type: Research Paper
title: "Dual-View Visual Contextualization for Web Navigation"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2402.04476v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: a9c163717b1c65e77d2ad4a567ef897f3b64a10c8e80f9bf871bd5cc512822bc
reviewed_chunks: 7
extracted_characters: 60350
source_id: source-5fd5c12dab10707d1819a65c77ef8caee4bec7ef91b855f1f42d0dd3c1e7be6f
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2402.04476v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2402.04476v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2402.04476v2#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2402.04476v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2402.04476v2#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2402.04476v2#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2402.04476v2#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2402.04476v2#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2402.04476v2#page=11
  - id: finding-10
    resource: https://arxiv.org/pdf/2402.04476v2#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2402.04476v2#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2402.04476v2#page=13

---

# Findings

- The authors developed DUAL-VCR to represent HTML elements using text and visual cues from nearby elements in webpage screenshots.[^finding-1]
- On the Mind2Web benchmark, which contains more than 2,000 tasks curated from 137 websites across 31 domains, the authors report that DUAL-VCR improved on MindAct across all three test splits, with an average gain of 3.7 percentage points over nine metrics.[^finding-2]
- The authors extend MindAct to test whether pairing HTML text with visual cues from nearby elements in rendered webpages improves candidate ranking and action prediction.[^finding-3]
- The authors evaluated DUAL-VCR on the Mind2Web dataset, which contains 2,350 tasks from 137 websites across 31 domains. They assessed generalization across tasks, websites, and domains using three test splits.[^finding-4]
- The authors report that top-ranked element recall rose from 25.4% to 38.4% with the combined text and visual model. The full system led on all nine action prediction metrics, including cross-task step success, which rose from 41.1% to 46.0%.[^finding-5]
- The authors report that combining the enhanced ranker and predictor raised step success from 41.1% to 46.0% on the cross-task split, from 30.0% to 32.5% on the cross-website split, and from 31.0% to 32.5% on the cross-domain split.[^finding-6]
- In the Mind2Web cross-task ablations, the authors found that five visual neighbors yielded the highest element accuracy among the tested settings for both the ranker and the predictor when each was varied separately.[^finding-7]
- The authors built DUAL-VCR on MindAct to test whether combining visual and textual features from candidate webpage elements and their nearby elements improves ranking for action prediction.[^finding-8]
- The authors describe Mind2Web as a benchmark of annotated web navigation tasks. They report 2,350 tasks across 137 websites in 31 domains and an average of 7.3 actions per task.[^finding-9]
- The authors tested whether visual neighbors still helped with a larger Flan-T5 predictor. On the Cross-Task split, they report that DUAL-VCR raised element accuracy from 51.4 to 54.2 percent and step success from 48.7 to 50.9 percent.[^finding-10]
- In the Cross-Task ranker comparison, the authors report 46.0 percent element accuracy using visual and textual features from nearby elements, compared with 44.1 percent using visual features from the full screenshot and 42.0 percent for the MindAct baseline.[^finding-11]
- On the Cross-Task split, the authors report 46.0 percent element accuracy with visual features pretrained on webpage screenshots, 45.2 percent with features pretrained on COCO natural images, and 44.6 percent with text features alone.[^finding-12]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2402.04476v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib272) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=91).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=4).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=6).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=8).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=10).
[^finding-9]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=11).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=12).
[^finding-11]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=12).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2402.04476v2#page=13).
