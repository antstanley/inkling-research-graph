---
type: Research Paper
title: "When BERT Plays the Lottery, All Tickets Are Winning"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2005.00561v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 2327005b5ce9d770f41480b9645a115a9c4704faef73643cc3fe2430c77f139b
reviewed_chunks: 10
extracted_characters: 88186
source_id: source-cd8047ec90e0f0af900fece337bc87b5a295a3bc413af84a058d0b0d2cebd4af
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2005.00561v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2005.00561v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2005.00561v2#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2005.00561v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2005.00561v2#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2005.00561v2#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2005.00561v2#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2005.00561v2#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2005.00561v2#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2005.00561v2#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/2005.00561v2#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2005.00561v2#page=13
  - id: finding-13
    resource: https://arxiv.org/pdf/2005.00561v2#page=14
  - id: finding-14
    resource: https://arxiv.org/pdf/2005.00561v2#page=18
  - id: finding-15
    resource: https://arxiv.org/pdf/2005.00561v2#page=20
  - id: finding-16
    resource: https://arxiv.org/pdf/2005.00561v2#page=18
  - id: finding-17
    resource: https://arxiv.org/pdf/2005.00561v2#page=21
  - id: finding-18
    resource: https://arxiv.org/pdf/2005.00561v2#page=22

---

# Findings

- The authors report that both magnitude and structured pruning yielded BERT subnetworks that achieved 90 percent of the full model’s performance.[^finding-1]
- The authors found that even some of the weakest subnetworks could achieve strong performance after their pretrained weights were restored and they were fine-tuned separately.[^finding-2]
- The authors report that magnitude pruning removed 10 to 15 percent more weights than structured pruning on seven of nine tasks.[^finding-3]
- The authors found that randomly sampled subnetworks usually matched the performance of selected subnetworks under structured pruning.[^finding-4]
- The authors report that the weakest structurally pruned subnetworks were competitive with the BiLSTM baseline using GloVe on five of nine tasks.[^finding-5]
- The authors report that agreement on which attention heads survived pruning was low across five random seeds, with Fleiss’ kappa ranging from 0.15 to 0.32 across tasks.[^finding-6]
- The authors report near-zero correlations between consistent head survival and heterogeneous attention patterns, with correlations of 0.015 for raw attention and 0.025 for normed attention.[^finding-7]
- The authors report that the selected subnetworks for MRPC and QNLI shared more than half their components, even though overlaps across tasks were generally modest.[^finding-8]
- The bibliography cites Gordon, Duh, and Andrews for research on how pruning BERT weights affects transfer learning.[^finding-9]
- The bibliography cites McCoy, Min, and Linzen for finding that BERT models with similar test set performance can vary widely in how they generalize.[^finding-10]
- The authors report that some BERT heads and layers survived pruning in every fine-tuning run, while others survived only with certain random seeds.[^finding-11]
- The authors found that the surviving BERT subnetwork varied from run to run on WNLI, suggesting that the model failed to find a consistent pattern for that task.[^finding-12]
- The authors show head and layer pruning results for RTE, MRPC, and QQP, with layers indexed from zero through eleven.[^finding-13]
- The authors report additional experiments that examined pruning attention heads and feed-forward blocks separately and together.[^finding-14]
- The authors report that randomly selected subnetworks and subnetworks made from the components least likely to survive pruning performed nearly as well as the same-sized subnetworks made from consistent survivors on six of nine GLUE tasks.[^finding-15]
- The authors report how many GLUE tasks each attention head or MLP survived on average, along with the standard deviation across five fine-tuning initializations.[^finding-16]
- The authors compare the distribution of attention patterns across all BERT self-attention heads and across the subset of heads that consistently survived pruning.[^finding-17]
- The authors measure how many attention heads and MLPs survive pruning in common for each pair of GLUE tasks. They also measure overlap among components that survived in every run for a given task.[^finding-18]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 10 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2005.00561v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=40).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=11).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=13).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=14).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=18).
[^finding-15]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=20).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=18).
[^finding-17]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=21).
[^finding-18]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2005.00561v2#page=22).
