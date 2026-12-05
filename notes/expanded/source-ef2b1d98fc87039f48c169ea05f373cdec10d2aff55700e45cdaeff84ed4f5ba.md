---
type: Research Paper
title: "Learning N:M Fine-grained Structured Sparse Neural Networks From Scratch"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2102.04010v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 2949c41712cb7d4e9469659a44e9c5bef76c749d5828edb3051d7bd8cc023176
reviewed_chunks: 6
extracted_characters: 52265
source_id: source-ef2b1d98fc87039f48c169ea05f373cdec10d2aff55700e45cdaeff84ed4f5ba
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2102.04010v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2102.04010v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2102.04010v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2102.04010v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2102.04010v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2102.04010v2#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2102.04010v2#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2102.04010v2#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2102.04010v2#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2102.04010v2#page=10
  - id: finding-11
    resource: https://arxiv.org/pdf/2102.04010v2#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2102.04010v2#page=14

---

# Findings

- The authors study training neural networks from scratch with fine-grained structured sparsity. They say that keeping two weights per group of four could double speed on Nvidia A100 GPUs without a drop in model performance.[^finding-1]
- The authors introduce Sparse Architecture Divergence to measure how the pattern of active connections changes during training.[^finding-2]
- The authors define structured sparsity by limiting how many weights in each consecutive group can be nonzero.[^finding-3]
- In a pilot experiment, the authors report lower top-1 accuracy for a sparse network trained with a standard straight-through estimator than for the dense network.[^finding-4]
- Sparse Architecture Divergence tracks changes in the binary masks that mark which individual connections are retained. The authors report more mask changes with sparse forward passes than with dense forward passes in their layer-by-layer comparison.[^finding-5]
- In their ResNet-18 experiments on ImageNet, the authors report that the refined straight-through estimator reduced architecture changes and brought the sparse model's top-1 accuracy close to that of the dense model.[^finding-6]
- The authors report that a sparse ResNet-50 retaining four of every eight weights reached 77.4 percent ImageNet top-1 accuracy, compared with 77.3 percent for the dense baseline.[^finding-7]
- The authors report that sparse RAFT used half as many parameters as dense RAFT on FlyingChairs, with endpoint error increasing from 0.86 to 0.88.[^finding-8]
- The authors illustrate six convolution kernels learned by a ResNet50 model trained with two nonzero weights per group of eight.[^finding-9]
- The bibliography cites Frankle and Carbin’s lottery ticket hypothesis, which concerns finding sparse neural networks that can be trained.[^finding-10]
- The authors report that sparse RegNetX016 reached 76.7 percent top-1 ImageNet validation accuracy at half the reported operation count of the dense model, which reached 76.8 percent.[^finding-11]
- The authors report that the FlyingChairs validation set contains 640 samples. They evaluate optical flow using endpoint error averaged over all pixels.[^finding-12]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2102.04010v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=40).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=12).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=10).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2102.04010v2#page=14).
