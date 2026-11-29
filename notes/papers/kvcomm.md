---
type: Research Paper
title: "KVComm: Online Cross-context KV-cache Communication for Efficient LLM-based Multi-agent Systems"
description: Training-free cross-context reuse using online estimates of prefix-induced cache changes.
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2510.12872
tags: [multi-agent, kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2510.12872v2
    title: "KVComm, arXiv v2"
---

See the [full extracted-text review](../expanded/W4415273654.md) for chunk-level findings and coverage.

# Mechanism

When agents share text after different prefixes, ordinary prefix caching cannot reuse the corresponding cache entries. KVComm first accounts for position shifts and then estimates the residual effect of the changed prefix. It maintains an online pool of contextual offsets sampled from actual prefill operations, matches a shared segment against those anchors, and recomputes when the matching rule finds insufficient support. This requires access to model-side caches and the positions of repeated segments.[^paper]

# Evidence

The authors test multi-agent retrieval, math and coding. The revised abstract reports more than 70% reuse across workloads and up to 7.8× TTFT speedup (about 430 ms to 55 ms) in a specific five-agent scenario. Its revision includes the first token's decoding latency. GSM8K sensitivity results expose a reuse–quality trade-off: one four-agent experiment reports 82.1% baseline accuracy, 80.6% at 73.4% reuse and 78.8% at 98.2% reuse. Treat the reported headline performance as conditional on agent topology, repetition, context length, model and matching thresholds.[^paper]

# Implication for overlapping agent calls

If requests differ only in an early agent identifier or instruction, exact prefix reuse only works up to that difference. KVComm addresses reusable text after such differences by using an approximation. It does not directly apply to a hosted endpoint that exposes only prompt text and ordinary automatic prefix caching.[^paper]

# Outgoing references

See the [academic reference frontier](frontier.md#kvcomm) for all bibliography entries.

[^paper]: KVComm, arXiv v2, sections 3–4 and appendix.
