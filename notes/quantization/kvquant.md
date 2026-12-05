---
type: Research Paper
title: "KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization"
resource: https://arxiv.org/abs/2401.18079
description: "KVQuant preserves large, channel-specific key activations by quantizing keys before rotary position encoding."
sources:
  - id: paper
    resource: https://arxiv.org/html/2401.18079
---

# KVQuant

KVQuant preserves large, channel-specific key activations by quantizing keys before rotary position encoding. It uses layer-specific levels and stores extreme values separately. In the reported three-bit experiments, perplexity rose by less than 0.1 on WikiText-2 and C4. For LLaMA-7B, the authors estimate sufficient cache capacity for one million tokens on an 80 GB A100 and ten million on eight GPUs. Capacity measures memory fit. The Inkling article separately tests whether generated answers recover the stored content.[^paper]

[^paper]: [Primary paper](https://arxiv.org/html/2401.18079).
