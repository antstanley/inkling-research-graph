---
type: Research Paper
title: "Cost-Efficient Large Language Model Serving for Multi-turn Conversations with CachedAttention"
description: "Hierarchical KV retention for continued conversations."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2403.19708
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2403.19708v3
    title: "Primary paper, arXiv 2403.19708v3"
---

See the [full extracted-text review](../expanded/W4393853379.md) for chunk-level findings and coverage.

# Finding

CachedAttention keeps past conversation states in a hierarchy, stages them layer by layer while the GPU works, and uses scheduler signals to decide where to place them. It also describes position handling for cache truncation at the context-window boundary. It reports reductions of up to 87% in TTFT on its multi-turn workloads. Its truncation technique is specific to the serving architecture.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#cachedattention) for outgoing citations.

[^paper]: Primary paper and its abstract.
