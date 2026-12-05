---
type: Research Paper
title: "Efficient Memory Management for Large Language Model Serving with PagedAttention"
description: "Paged virtual memory for token states in vLLM."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2309.06180
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2309.06180v1
    title: "Primary paper, arXiv 2309.06180v1"
---

See the [full extracted-text review](../expanded/W4387321091.md) for chunk-level findings and coverage.

# Finding

PagedAttention separates logical token blocks from physical storage, so a sequence can grow without reserving contiguous space. Shared logical prefixes can refer to existing physical blocks, with copy-on-write when required. The vLLM paper reports 2–4× throughput at matched latency compared with its contemporary baselines. Paging efficiently represents reusable state, but exact matching and cache retention still depend on serving policy.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#pagedattention) for outgoing citations.

[^paper]: Primary paper and its abstract.
