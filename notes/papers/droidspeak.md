---
type: Research Paper
title: "DroidSpeak: KV Cache Sharing for Cross-LLM Communication and Multi-LLM Serving"
description: "Share cache layers across same-architecture models with selective layer recomputation."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2411.02820
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2411.02820v4
    title: "Primary paper, arXiv 2411.02820v4"
---

See the [full extracted-text review](../expanded/W4404432441.md) for chunk-level findings and coverage.

# Finding

Specialized models can see the same prefix without generating identical transformer states. DroidSpeak reuses some layers across model instances with the same architecture and recomputes others, pipelining cache transfers and computation. The authors report up to 4× throughput and about 3.1× faster prefill versus no cross-model sharing. Matching architectures and access to layer caches are important prerequisites.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#droidspeak) for outgoing citations.

[^paper]: Primary paper and its abstract.
