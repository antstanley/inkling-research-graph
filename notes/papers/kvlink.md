---
type: Research Paper
title: "KVLink: Accelerating Large Language Models via Efficient KV Cache Reuse"
description: "Join caches computed independently for multiple documents."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2502.16002
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2502.16002v4
    title: "Primary paper, arXiv 2502.16002v4"
---

See the [full extracted-text review](../expanded/W4414836780.md) for chunk-level findings and coverage.

# Finding

KVLink precomputes a cache per document, adjusts the positions after concatenation, and uses trainable linking tokens to recover cross-document attention. The authors report up to 96% lower TTFT versus standard inference in their setup. The trained tokens distinguish it from a training-free adaptation of an existing prompt layout.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#kvlink) for outgoing citations.

[^paper]: Primary paper and its abstract.
