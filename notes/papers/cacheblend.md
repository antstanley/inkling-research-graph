---
type: Research Paper
title: "CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion"
description: "Selective recomputation of independently cached chunks restores important cross-chunk effects."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2405.16444
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2405.16444v3
    title: "Primary paper, arXiv 2405.16444v3"
---

See the [full extracted-text review](../expanded/W4408848702.md) for chunk-level findings and coverage.

# Finding

When retrieved passages arrive in varying combinations, a standalone passage cache lacks the influence of text that precedes it. CacheBlend recomputes selected token states in reused passages and overlaps recomputation with cache loading. The authors report a 2.2–3.3× TTFT improvement compared with full recomputation on their benchmarks. Relevance to agents is strongest for recurring chunks beyond a divergent prefix and assumes control of model serving.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#cacheblend) for outgoing citations.

[^paper]: Primary paper and its abstract.
