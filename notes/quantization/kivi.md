---
type: Research Paper
title: "KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache"
resource: https://arxiv.org/abs/2402.02750
description: "KIVI groups keys by channel and values by token because large key activations tend to persist in particular channels."
sources:
  - id: paper
    resource: https://arxiv.org/html/2402.02750
---

# KIVI

KIVI groups keys by channel and values by token because large key activations tend to persist in particular channels. This asymmetry allows two-bit cache storage without model tuning. Across the tested Llama, Falcon and Mistral workloads, the authors report a 2.6-fold reduction in peak memory including model weights. In their serving setup the additional batch capacity raised throughput by 2.35–3.47 times. The throughput result concerns concurrent requests.[^paper]

[^paper]: [Primary paper](https://arxiv.org/html/2402.02750).
