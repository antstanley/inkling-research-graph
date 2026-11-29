---
type: Research Paper
title: "Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving"
description: "Separate prefill and decoding with a cache-aware scheduler."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2407.00079
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2407.00079v5
    title: "Primary paper, arXiv 2407.00079v5"
---

See the [full extracted-text review](../expanded/W4416249188.md) for chunk-level findings and coverage.

# Finding

Mooncake runs prefill and decoding on separate pools and uses CPU memory and storage for reusable state. Its scheduler accounts for KV location and SLO constraints, and it describes early admission rejection under overload. The authors report 75% more requests handled on real workloads. This is evidence about a specific end-to-end serving deployment.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#mooncake) for outgoing citations.

[^paper]: Primary paper and its abstract.
