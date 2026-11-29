---
type: Research Paper
title: "SGLang: Efficient Execution of Structured Language Model Programs"
description: "Radix-tree prefix reuse and structured generation."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2312.07104
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2312.07104v2
    title: "Primary paper, arXiv 2312.07104v2"
---

See the [full extracted-text review](../expanded/W4415797413.md) for chunk-level findings and coverage.

# Finding

SGLang pairs a frontend for parallel generation and structured control flow with a runtime that stores reusable prefix states in a radix tree. Its workloads include agent control and nested language-model workflows, with up to 6.4× throughput reported against its baselines. The result combines several optimizations and cannot all be attributed to prefix reuse.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#sglang) for outgoing citations.

[^paper]: Primary paper and its abstract.
