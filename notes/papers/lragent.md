---
type: Research Paper
title: "LRAgent: Efficient KV Cache Sharing for Multi-LoRA LLM Agents"
description: "Share a frozen backbone's cache and handle role-specific adapters separately."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2602.01053
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2602.01053v2
    title: "Primary paper, arXiv 2602.01053v2"
---

See the [full extracted-text review](../expanded/W7127353950.md) for chunk-level findings and coverage.

# Finding

LRAgent exploits agents that share a model backbone and differ through LoRA adapters. It splits cache states into a common component and a compact adapter contribution. Its attention kernel consumes low-rank contributions without expanding them into a dense cache. The authors report performance close to fully shared caching with answer quality near the nonsharing baseline on their agentic QA tasks. The shared adapter architecture and serving-engine changes limit direct transfer to commercial text APIs.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#lragent) for outgoing citations.

[^paper]: Primary paper and its abstract.
