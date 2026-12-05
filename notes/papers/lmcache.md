---
type: Research Paper
title: "LMCache: An Efficient KV Cache Layer for Enterprise-Scale LLM Inference"
description: "Move caches beyond GPU memory and share them across compatible requests and workers."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2510.09665
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2510.09665v2
    title: "Primary paper, arXiv 2510.09665v2"
---

See the [full extracted-text review](../expanded/W4417150458.md) for chunk-level findings and coverage.

# Finding

LMCache connects to engines such as vLLM and SGLang and uses batched data movement and overlapping I/O to transfer state across GPUs, CPU memory, storage and networks. Its documented use cases include prefix caching and prefill/decode disaggregation. The paper reports up to 15× throughput with vLLM on its workloads, and observes that context truncation can halve prefix hit rates. The latter is directly relevant to orchestration policies that prune or rewrite the beginning of a prompt.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#lmcache) for outgoing citations.

[^paper]: Primary paper and its abstract.
