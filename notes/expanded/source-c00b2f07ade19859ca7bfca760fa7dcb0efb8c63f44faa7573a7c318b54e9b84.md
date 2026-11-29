---
type: Research Paper
title: "One-Shot Sensitivity-Aware Mixed Sparsity Pruning for Large Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2310.09499v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: 89cc514d8adb3dadab9e398737b6c456cd2283e294df23e2fd4e560040469efa
reviewed_chunks: 3
extracted_characters: 25765
source_id: source-c00b2f07ade19859ca7bfca760fa7dcb0efb8c63f44faa7573a7c318b54e9b84
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2310.09499v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2310.09499v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2310.09499v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2310.09499v2#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2310.09499v2#page=4
  - id: finding-6
    resource: https://arxiv.org/pdf/2310.09499v2#page=4

---

# Findings

- The authors propose a one-shot pruning method that uses Hessian sensitivity to vary sparsity across a language model. They report reaching at least 50% sparsity without retraining.[^finding-1]
- The authors combine two existing saliency criteria to select which weights to prune.[^finding-2]
- At 50% overall sparsity, the authors report lower perplexity than SparseGPT across three 13-billion-parameter models and higher zero-shot accuracy across the evaluated LLaMA and LLaMA2 variants.[^finding-3]
- The authors observed that the bottom and top layers tended to be more sensitive to changes in their weights than the intermediate layers.[^finding-4]
- The authors conclude that their mixed sparsity method reduces pruning error compared with SparseGPT at the same overall sparsity, with a larger advantage at very high sparsity.[^finding-5]
- The authors report that their pruning method works with quantization and plan to explore mixed-precision quantization in future work.[^finding-6]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 3 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.

# Edition

CacheGen’s bibliography credits three authors and dates the arXiv preprint to 2024. Version 2 is the only revision matching both fields. Versions 3 and 4 name six authors. The ICASSP paper has its own DOI, and its PDF returned HTTP 418. [CacheGen bibliography](https://arxiv.org/html/2310.07240v6#bib.bib120) · [arXiv v2](https://arxiv.org/abs/2310.09499v2) · [ICASSP DOI](https://doi.org/10.1109/ICASSP48485.2024.10445737)

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2310.09499v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2310.09499v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2310.09499v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2310.09499v2#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2310.09499v2#page=4).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2310.09499v2#page=4).
