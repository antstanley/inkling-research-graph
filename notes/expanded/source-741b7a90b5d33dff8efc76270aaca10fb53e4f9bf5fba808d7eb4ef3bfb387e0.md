---
type: Research Paper
title: "Stochastic subGradient Methods with Linear Convergence for Polyhedral Convex Optimization"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1510.01444v4
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 7b1ee8001847d844084d4f44dc73d9b69fdd10a46a1caac287b6872d09201e45
reviewed_chunks: 5
extracted_characters: 41320
source_id: source-741b7a90b5d33dff8efc76270aaca10fb53e4f9bf5fba808d7eb4ef3bfb387e0
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1510.01444v4#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/1510.01444v4#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/1510.01444v4#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/1510.01444v4#page=7
  - id: finding-5
    resource: https://arxiv.org/pdf/1510.01444v4#page=9
  - id: finding-6
    resource: https://arxiv.org/pdf/1510.01444v4#page=11
  - id: finding-7
    resource: https://arxiv.org/pdf/1510.01444v4#page=12
  - id: finding-8
    resource: https://arxiv.org/pdf/1510.01444v4#page=17
  - id: finding-9
    resource: https://arxiv.org/pdf/1510.01444v4#page=17

---

# Findings

- The authors show that restarted stochastic subgradient descent can converge linearly for nonsmooth convex problems with polyhedral epigraphs, even when the objective lacks strong convexity.[^finding-1]
- The authors extend the polyhedral error bound to unbounded feasible polyhedra, allowing it to apply to many unconstrained machine learning problems.[^finding-2]
- Under the stated assumptions, the authors prove that restarted subgradient descent halves the bound on the objective gap with each epoch. For stochastic subgradients, the bound applies to the expected gap.[^finding-3]
- The authors prove that restarted optimal regularized dual averaging converges linearly in expectation for nonsmooth composite problems under their polyhedral and boundedness assumptions.[^finding-4]
- For a feasible set that is a polytope, the authors propose using the gap between the primal and dual objectives to decide when to restart without knowing the polyhedral error bound constant.[^finding-5]
- The authors explain that the Lovász extension has the same minimum value on the unit cube as the original submodular set function.[^finding-6]
- Under the stated assumptions, the authors show that a level set of the continuous solution inherits the objective gap guarantee for the original submodular minimization problem.[^finding-7]
- Gong and Ye study linear convergence for a variance-reduced projected stochastic gradient method without strong convexity.[^finding-8]
- Wang and Lin analyze the iteration complexity of feasible descent methods for convex optimization.[^finding-9]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The source citation identifies the arXiv family 1510.01444. The review covers v4 as a representative. [Citing source](https://arxiv.org/pdf/1608.03983v5#page=13).

**Revision history.** ArXiv v5 is the withdrawal notice. It directs readers to the merged manuscript at arXiv 1512.03107. [Withdrawal notice](https://arxiv.org/abs/1510.01444v5) [Merged manuscript](https://arxiv.org/abs/1512.03107).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=2).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=5).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=7).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=9).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=11).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=12).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=17).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1510.01444v4#page=17).
