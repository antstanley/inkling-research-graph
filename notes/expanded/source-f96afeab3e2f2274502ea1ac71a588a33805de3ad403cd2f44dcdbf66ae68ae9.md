---
type: Research Paper
title: "Learning Continuous Semantic Representations of Symbolic Expressions"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1611.01423v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: eaa31a2c72f59b2b2079d012624654ed5a778052b662878e9fbfb9557cbf407b
reviewed_chunks: 6
extracted_characters: 49267
source_id: source-f96afeab3e2f2274502ea1ac71a588a33805de3ad403cd2f44dcdbf66ae68ae9
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1611.01423v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1611.01423v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1611.01423v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/1611.01423v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/1611.01423v2#page=4
  - id: finding-6
    resource: https://arxiv.org/pdf/1611.01423v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/1611.01423v2#page=6
  - id: finding-8
    resource: https://arxiv.org/pdf/1611.01423v2#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/1611.01423v2#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/1611.01423v2#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/1611.01423v2#page=12

---

# Findings

- The authors introduce neural equivalence networks to map symbolically different expressions with the same meaning to identical or highly similar vectors.[^finding-1]
- The authors report that neural equivalence networks outperformed recursive and recurrent neural baselines on boolean and polynomial expression benchmarks.[^finding-2]
- The authors found unit normalization important for training multilayer recursive networks because it partly mitigated diminishing and exploding gradients.[^finding-3]
- Subexpression autoencoding jointly reconstructs parent and child representations to encourage embeddings that retain meaning and make child representations predictable from their tree neighbors.[^finding-4]
- The authors train EQNETs on expression trees grouped by semantic equivalence.[^finding-5]
- Across 11 train and test pairs, the authors report that EQNET led the baselines when trained on simpler expressions and evaluated on more complex ones.[^finding-6]
- The authors report that removing subexpression autoencoding reduced average area under the nearest-neighbor score curve by 16.8 percent for familiar classes and 19.7 percent for held-out classes.[^finding-7]
- The authors report that EQNETs outperformed the alternatives they evaluated for learning representations of symbolic expressions.[^finding-8]
- The authors report that performance declined as the number of variables increased and tended to be worse for expressions with more complex operators.[^finding-9]
- The authors evaluated compositionality by testing models trained on simpler datasets across both seen and unseen equivalence class settings.[^finding-10]
- The authors averaged receiver operating characteristic curves across datasets and presented separate results for seen and unseen equivalence classes.[^finding-11]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 1611.01423v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2206.04615v3#page=54).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=4).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=6).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=10).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1611.01423v2#page=12).
