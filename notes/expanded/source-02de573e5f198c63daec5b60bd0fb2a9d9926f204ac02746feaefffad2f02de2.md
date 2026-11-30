---
type: Research Paper
title: "Tur[k]ingBench: A Challenge Benchmark for Web Agents"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2403.11905v4
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 4f469197b2d889fd365de49a502739aa6aae0aca1b9c22cd169056c4f5ddd127
reviewed_chunks: 6
extracted_characters: 56492
source_id: source-02de573e5f198c63daec5b60bd0fb2a9d9926f204ac02746feaefffad2f02de2
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2403.11905v4#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2403.11905v4#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2403.11905v4#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2403.11905v4#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2403.11905v4#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2403.11905v4#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2403.11905v4#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2403.11905v4#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2403.11905v4#page=14
  - id: finding-10
    resource: https://arxiv.org/pdf/2403.11905v4#page=17

---

# Findings

- TURKINGBENCH evaluates whether language and vision models can complete annotation tasks on web pages originally designed for crowdworkers. The authors report 32.2K instances across 158 tasks in the abstract.[^finding-1]
- The authors report that GPT4 performed above chance but remained below the estimated benchmark ceiling. Qwen2 led the open-source models they evaluated.[^finding-2]
- The authors developed TURKINGBENCH to standardize evaluation of web agents on crowdsourced annotation tasks served in a Turkle test environment. They report 36,200 input-output instances across 158 tasks, averaging 15.6 fields per task.[^finding-3]
- The benchmark compares model responses with crowdworker labels using scores tailored to each field type. The authors allocated 125 tasks to training, 16 to standard testing, and 17 to a challenge split reserved for future experiments.[^finding-4]
- The authors report aggregate scores of 41.7% for GPT4-V and 34.1% for Qwen2, compared with 7.8% for the no-action baseline and 100% for the oracle.[^finding-5]
- The authors report a best aggregate score of 41.7% for GPT4-V with full task text. They found notable differences between the text-only and vision-language configurations on 9 of 16 tasks.[^finding-6]
- In a human review covering all 16 tasks, one author agreed with 80 of the 134 successfully parsed GPT4o responses, or about 60%.[^finding-7]
- The authors identify the ARCH Rockfish cluster as the source of GPU computing resources for their experiments.[^finding-8]
- The authors introduce TURKINGBENCH and provide in-context learning baselines to assess how well models handle extended directions and multimodal reasoning on web pages designed for human users.[^finding-9]
- The authors identify GPT4-v as the best-performing model in their reported comparison. Their examples show both agreement and disagreement between automatic and human evaluations.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2403.11905v4 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib418) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=95).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=3).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=7).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=9).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=10).
[^finding-9]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=14).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.11905v4#page=17).
