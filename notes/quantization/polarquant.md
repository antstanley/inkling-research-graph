---
type: Research Paper
title: "PolarQuant: Quantizing KV Caches with Polar Transformation"
resource: https://arxiv.org/abs/2502.02617
description: "PolarQuant rotates cache vectors, recursively expresses them in polar coordinates and quantizes their angles."
sources:
  - id: paper
    resource: https://arxiv.org/html/2502.02617
---

# PolarQuant

PolarQuant rotates cache vectors, recursively expresses them in polar coordinates and quantizes their angles. The random preconditioning gives the angles a predictable distribution, allowing the encoder to avoid storing a separate scale and zero point for each block. On the authors’ long-context evaluation, their configuration compressed the cache by more than 4.2 times. The quality result depends on the tasks, precision and baselines in that evaluation.[^paper]

[^paper]: [Primary paper](https://arxiv.org/html/2502.02617).
