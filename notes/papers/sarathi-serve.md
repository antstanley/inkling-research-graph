---
type: Research Paper
title: "Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve"
description: "Schedule prefill in chunks to reduce interference with decoding."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2403.02310
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2403.02310v3
    title: "Primary paper, arXiv 2403.02310v3"
---

See the [full extracted-text review](../expanded/W4392489911.md) for chunk-level findings and coverage.

# Finding

Sarathi-Serve divides large prefills into chunks that can run alongside ongoing decodes. It aims to preserve interactive tail latency while increasing serving capacity. This is useful as a control when interpreting parallel-agent tests because scheduler contention can change TTFT even if the cache hit rate is constant.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#sarathi-serve) for outgoing citations.

[^paper]: Primary paper and its abstract.
