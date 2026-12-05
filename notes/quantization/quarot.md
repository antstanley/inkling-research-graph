---
type: Research Paper
title: "QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs"
resource: https://arxiv.org/abs/2404.00456
description: "QuaRot uses Hadamard rotations to spread activation outliers across coordinates before rounding."
sources:
  - id: paper
    resource: https://arxiv.org/html/2404.00456
---

# QuaRot

QuaRot uses Hadamard rotations to spread activation outliers across coordinates before rounding. Compensating transformations preserve the full-precision computation while making weights, activations and the KV cache easier to represent with four bits. Its Llama 2-70B evaluation retained 99% of baseline zero-shot performance. The reported 2.16-fold prefill speedup was measured on an RTX 3090. These experiments explain the motivation for rotating cache entries in the Inkling engine.[^paper]

[^paper]: [Primary paper](https://arxiv.org/html/2404.00456).
