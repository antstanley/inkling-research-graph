---
type: Research Paper
title: "COLA: A Scalable Multi-Agent Framework For Windows UI Task Automation"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2503.09263v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: da7398262475c72616acfe898b535236c05dd46c6d10d5158e7c5fbe5c7c751e
reviewed_chunks: 9
extracted_characters: 83030
source_id: source-bce0d99ce1a62fda9b444df2befab27b80c4aa2558c3c386af61232ab1713f7b
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2503.09263v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2503.09263v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2503.09263v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2503.09263v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2503.09263v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2503.09263v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2503.09263v1#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2503.09263v1#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/2503.09263v1#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2503.09263v1#page=10
  - id: finding-11
    resource: https://arxiv.org/pdf/2503.09263v1#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2503.09263v1#page=13
  - id: finding-13
    resource: https://arxiv.org/pdf/2503.09263v1#page=15
  - id: finding-14
    resource: https://arxiv.org/pdf/2503.09263v1#page=17
  - id: finding-15
    resource: https://arxiv.org/pdf/2503.09263v1#page=18
  - id: finding-16
    resource: https://arxiv.org/pdf/2503.09263v1#page=20
  - id: finding-17
    resource: https://arxiv.org/pdf/2503.09263v1#page=21
  - id: finding-18
    resource: https://arxiv.org/pdf/2503.09263v1#page=21

---

# Findings

- COLA assigns Windows interface tasks to specialized agents and lets users roll back to an earlier response state to correct an error and resume.[^finding-1]
- The authors report that COLA averaged 31.89% on GAIA, outperforming the baselines they compared that did not integrate web APIs.[^finding-2]
- COLA combines screenshots with information about interactive controls to help agents interpret the current desktop state.[^finding-3]
- Each agent keeps its own short-term record of the current task and uses relevant long-term records from completed tasks to inform decisions.[^finding-4]
- COLA has a separate reviewer that evaluates a decision agent’s action against its intended and observed effects and provides feedback when they diverge.[^finding-5]
- The authors report that COLA averaged 31.89% exact match on GAIA, compared with 25.91% for MMAC and 38.21% for DynaSaur.[^finding-6]
- The authors report that replacing COLA’s pool of specialized agents with a single agent reduced the average GAIA test score from 31.89% to 23.26%.[^finding-7]
- The researchers provided human guidance during validation and evaluated COLA’s autonomous performance on the test set.[^finding-8]
- The authors report that they observed no harmful actions during their experiments and recommend evaluating autonomous desktop agents in controlled virtual environments.[^finding-9]
- The authors identify the effort of manually designing agents for different scenarios as a barrier to expanding the range of tasks COLA can handle.[^finding-10]
- COLA groups actions by domain and limits their use to agents assigned to that domain. The authors designed these boundaries to reduce redundancy and clarify each agent’s responsibilities.[^finding-11]
- The authors describe how COLA uses information about specialist capabilities to help planners break down tasks and schedulers assign the resulting subtasks.[^finding-12]
- In a case study, the authors show how a person used role switching to revise a plan after the system assigned a subtask to an unsuitable specialist.[^finding-13]
- The framework assigns high-level planning and subtask scheduling to separate roles. The scheduler uses specialist capabilities to decide where subtasks belong.[^finding-14]
- COLA’s reviewer assesses whether desktop actions succeed. The design accounts for actions that can succeed without producing a visible change.[^finding-15]
- COLA defines a specialist role for logical reasoning and calculations, with human assistance available for tasks beyond the specialist’s capabilities.[^finding-16]
- The COLA preprint describes a multi-agent framework for automating Windows user interface tasks. Its decision agents include a programmer, a file manager, and an application manager.[^finding-17]
- The framework gives agents a structured way to pass information to one another and report problems encountered during a task.[^finding-18]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2503.09263v1. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib332) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=93).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=9).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=10).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=13).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=15).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=17).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=18).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=20).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=21).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2503.09263v1#page=21).
