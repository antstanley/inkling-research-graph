---
type: Research Paper
title: "ScaleSim: Serving Large-Scale Multi-Agent Simulation with Invocation Distance-Based Memory Management"
description: "Prioritize agent state by estimated future invocation order."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2601.21473
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2601.21473v1
    title: "Primary paper, arXiv 2601.21473v1"
---

See the [full extracted-text review](../expanded/W7126190474.md) for chunk-level findings and coverage.

# Finding

ScaleSim observes that only some simulation agents run at once and that invocation order is often predictable. It exploits estimated distance to an agent's next invocation to prefetch or evict state, including private prefixes, models and adapters. It reports up to 1.74× speedup compared with SGLang on simulation benchmarks.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#scalesim) for outgoing citations.

[^paper]: Primary paper and its abstract.
