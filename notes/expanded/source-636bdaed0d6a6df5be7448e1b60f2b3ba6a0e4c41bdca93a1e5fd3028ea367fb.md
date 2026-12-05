---
type: Research Paper
title: "HTLM: Hyper-Text Pre-Training and Prompting of Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2107.06955v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: dce0f76ccc3d05a362ec0fed1f28f2894054ec1967c6f0eaa146dc66bf427cf6
reviewed_chunks: 5
extracted_characters: 45519
source_id: source-636bdaed0d6a6df5be7448e1b60f2b3ba6a0e4c41bdca93a1e5fd3028ea367fb
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2107.06955v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2107.06955v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2107.06955v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2107.06955v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2107.06955v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2107.06955v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2107.06955v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2107.06955v1#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2107.06955v1#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2107.06955v1#page=14

---

# Findings

- The authors report training HTLM on 23 terabytes of simplified HTML from Common Crawl, retaining markup that can convey document structure and category information.[^finding-1]
- The authors report that HTLM improved zero-shot summarization by up to eight ROUGE-1 points over the best previously reported results.[^finding-2]
- The authors show that size hints let HTLM generate summaries of different lengths from the same template, making the template easier to reuse across related tasks.[^finding-3]
- The authors evaluate HTLM on summarization and other natural language generation tasks, using ROUGE as the primary metric for summarization.[^finding-4]
- The authors report that manually prompted HTLM improved zero-shot summarization results on all four datasets, with a gain of more than eight ROUGE-L F1 points on Gigaword.[^finding-5]
- The authors report that HTLM surpassed GPT-3 Medium on three of four zero-shot classification tasks and GPT-3 Large on RTE.[^finding-6]
- The authors estimate that structured prompts reduced the amount of training data HTLM needed to match a classification head across all five datasets, with the largest estimated savings on MNLI.[^finding-7]
- The authors attribute the entire training-data advantage of prompting HTLM on CB to the prompt pattern itself.[^finding-8]
- Wang and colleagues introduced GLUE as a benchmark and analysis platform for natural language understanding.[^finding-9]
- The authors list separate learning rates, maximum update counts, and sentence limits for seven GLUE tasks.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2107.06955v1. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=162).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=12).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2107.06955v1#page=14).
