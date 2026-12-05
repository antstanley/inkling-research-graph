---
type: Research Paper
title: "PERP: Rethinking the Prune-Retrain Paradigm in the Era of LLMs"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2312.15230v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: fe5bfababf3a3c6de02af75d42643a5ed6338c78e542e6e874016d44e488ea27
reviewed_chunks: 7
extracted_characters: 63612
source_id: source-9ab01fa63eae0421ec0557564655ffdd77ebaec7b9fabbf4a2cf96b0d2a7f1e4
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2312.15230v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2312.15230v1#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2312.15230v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2312.15230v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2312.15230v1#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2312.15230v1#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2312.15230v1#page=13
  - id: finding-8
    resource: https://arxiv.org/pdf/2312.15230v1#page=13
  - id: finding-9
    resource: https://arxiv.org/pdf/2312.15230v1#page=13
  - id: finding-10
    resource: https://arxiv.org/pdf/2312.15230v1#page=15

---

# Findings

- The authors report that retraining just 0.27% to 0.35% of OPT model parameters after pruning produced performance comparable to full retraining across several sparsity levels.[^finding-1]
- The authors illustrate how pruning can weaken learned features while preserving useful information. In their example, a filter in the pruned network still highlights the dog's back, but less strongly.[^finding-2]
- The authors report that updating 0.21% of ResNet-50 parameters nearly matched the ImageNet accuracy of full retraining after pruning up to 70% of the model's parameters.[^finding-3]
- On the same hardware with OPT-2.7B, the authors report that PERP increased retraining throughput from 3,500 to 6,400 training tokens per second.[^finding-4]
- At 90% sparsity on ImageNet, the authors report that gradually unfreezing ResNet-50 from output to input kept mean test accuracy within 0.46 percentage points of full iterative pruning and retraining across two to five cycles.[^finding-5]
- The authors report that their parameter-efficient approach could retrain language models with up to 30 billion parameters on a single NVIDIA A100 within minutes.[^finding-6]
- The authors use pretrained Hugging Face models for language tasks and perform the retraining themselves for computer vision tasks.[^finding-7]
- The authors report dense image classification performance using top-1 test accuracy, the percentage of test samples correctly classified.[^finding-8]
- The authors report 76.12% top-1 test accuracy for unpruned ResNet-50 on ImageNet.[^finding-9]
- At 70% sparsity, the authors report a mean perplexity of 21.66 for OPT-30B with PERP, which trained 0.09% of parameters. The model without retraining reached 28170.72.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2312.15230v1 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=41).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=4).
[^finding-3]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=5).
[^finding-4]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=6).
[^finding-5]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=8).
[^finding-6]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=8).
[^finding-7]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=13).
[^finding-8]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=13).
[^finding-9]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=13).
[^finding-10]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2312.15230v1#page=15).
