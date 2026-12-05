---
type: Research Paper
title: "QJL: 1-Bit Quantized JL Transform for KV Cache Quantization with Zero Overhead"
resource: https://arxiv.org/abs/2406.03482
description: "QJL stores the signs of a random projection of each key and estimates attention scores against projected queries."
sources:
  - id: paper
    resource: https://arxiv.org/html/2406.03482
---

# QJL

QJL stores the signs of a random projection of each key and estimates attention scores against projected queries. Its asymmetric estimator is unbiased and dispenses with the usual per-block scale and zero point. One bit describes each projected coordinate. The reported end-to-end three-bit cache configuration used over five times less cache memory in the evaluated models. This distinction matters when comparing the representation cost of keys with the size of an entire cache.[^paper]

[^paper]: [Primary paper](https://arxiv.org/html/2406.03482).
