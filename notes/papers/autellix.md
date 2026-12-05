---
type: Research Paper
title: "Autellix: An Efficient Serving Engine for LLM Agents as General Programs"
description: "Schedule model calls in the context of a whole agent program."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2502.13965
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2502.13965v1
    title: "Primary paper, arXiv 2502.13965v1"
---

See the [full extracted-text review](../expanded/W4407800405.md) for chunk-level findings and coverage.

# Finding

Autellix intercepts model calls and uses program-level history to preempt and prioritize work. It tackles the accumulation of queue delays and head-of-line blocking in sequential and distributed agent programs. The paper reports 4–15× program throughput at matched latency versus its serving baselines. The performance result concerns program scheduling as well as individual-request execution.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#autellix) for outgoing citations.

[^paper]: Primary paper and its abstract.
