---
type: Research Paper
title: "The LLM Surgeon"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2312.17244v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 4931fad938deb4c33e1c9a96aba3ba63f5c06e14bea1da5da422642c3da5eafd
reviewed_chunks: 7
extracted_characters: 64368
source_id: source-b711a03d4be5cbb83e65c4c9d7242a914143ac3fbaf6d239b6e9ffdeb6eef056
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2312.17244v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2312.17244v1#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2312.17244v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2312.17244v1#page=7
  - id: finding-5
    resource: https://arxiv.org/pdf/2312.17244v1#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2312.17244v1#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2312.17244v1#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2312.17244v1#page=13
  - id: finding-9
    resource: https://arxiv.org/pdf/2312.17244v1#page=15
  - id: finding-10
    resource: https://arxiv.org/pdf/2312.17244v1#page=17
  - id: finding-11
    resource: https://arxiv.org/pdf/2312.17244v1#page=18
  - id: finding-12
    resource: https://arxiv.org/pdf/2312.17244v1#page=19
  - id: finding-13
    resource: https://arxiv.org/pdf/2312.17244v1#page=20

---

# Findings

- The authors investigate data-driven compression of pretrained language models as an alternative to training smaller models from scratch.[^finding-1]
- The Fisher approximation represents each layer block as a Kronecker product of smaller matrices, reducing the memory needed to estimate loss curvature.[^finding-2]
- LLM Surgeon estimates removal costs independently, then accounts for correlations when updating the remaining weights after pruning.[^finding-3]
- The authors report that pruning in more stages improved compression performance and that higher sparsity generally required more stages.[^finding-4]
- The authors report that using correlations within and between rows and columns improved structured pruning performance, with the largest gains on Llama 2.[^finding-5]
- The authors report that LLM Surgeon achieved lower test perplexity than the baselines on all four OPT models in the semi-structured compression benchmark.[^finding-6]
- The authors found that structured pruning of OPT-125m removed relatively more weights in the first layer and fewer in the middle layers.[^finding-7]
- The authors derive the expected loss and weight updates for pruning individual weights, rows, and columns. Their structured derivation accounts for correlations among weights removed together.[^finding-8]
- The authors use Wikitext-2 for most of their experiments and draw on Wikipedia subsets for the French, German, and Italian experiments.[^finding-9]
- At 80 percent of the original Llama-v2 13B size, the authors report an average downstream score of 72.12 percent for LLM Surgeon and 71.11 percent for K-OBD.[^finding-10]
- The authors report that each compressed OPT-125m model had its lowest perplexity on the language used for compression among the four languages tested.[^finding-11]
- The authors report that structured pruning of Llama-7B took 17 hours and 8 minutes with LLM Surgeon and 16 hours and 58 minutes with K-OBD. Both runs used four 80 GB H100 GPUs.[^finding-12]
- The authors report that adding Kronecker factors reduced approximation error in their illustration. In pruning experiments, they found that a two-factor approximation either offered no performance benefit or ran too slowly.[^finding-13]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2312.17244v1 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=41).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=5).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=7).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=8).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=9).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=13).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=15).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=17).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=18).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=19).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2312.17244v1#page=20).
