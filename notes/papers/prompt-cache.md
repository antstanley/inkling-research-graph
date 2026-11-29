---
type: Research Paper
title: "Prompt Cache: Modular Attention Reuse for Low-Latency Inference"
description: "Schema-defined prompt segments with precomputed attention states."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2311.04934
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2311.04934v2
    title: "Primary paper, arXiv 2311.04934v2"
---

See the [full extracted-text review](../expanded/W4388584589.md) for chunk-level findings and coverage.

# Finding

Prompt Cache introduces a schema to name recurring text modules and assign positions that are stable under composition. Its prototype reported lower TTFT on longer document-based inputs. The interface needs engine support, and module-based state reuse differs from conventional opaque request caching.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#prompt-cache) for outgoing citations.

[^paper]: Primary paper and its abstract.
