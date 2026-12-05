---
type: Research Paper
title: "TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate"
resource: https://arxiv.org/abs/2504.19874
description: "TurboQuant rotates a vector and applies scalar quantizers matched to the resulting coordinate distribution."
sources:
  - id: paper
    resource: https://arxiv.org/html/2504.19874
---

# TurboQuant

TurboQuant rotates a vector and applies scalar quantizers matched to the resulting coordinate distribution. When estimating inner products, it also sketches the quantization residual with a one-bit transform to correct the bias. This separates two objectives relevant to attention caches, namely reconstructing a key and estimating its dot product with a query. The authors report matching baseline quality at 3.5 bits per channel on the cache tasks they tested and a small decline at 2.5 bits.[^paper]

[^paper]: [Primary paper](https://arxiv.org/html/2504.19874).
