---
type: Research Paper
title: "TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications"
description: "Manage cache placement using tool waits and agent-graph priorities."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2510.18586
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2510.18586v5
    title: "Primary paper, arXiv 2510.18586v5"
---

See the [full extracted-text review](../expanded/W4415909411.md) for chunk-level findings and coverage.

# Finding

TokenCake anticipates tool execution waits to move idle states out of GPU memory and reload them before the agent resumes. It also reserves GPU capacity for agents driving the critical path. The paper reports up to 47.06% end-to-end latency reduction versus vLLM under memory pressure. The optimization targets workflow scheduling and memory placement, a different mechanism from shared-prefix construction.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#tokencake) for outgoing citations.

[^paper]: Primary paper and its abstract.
