---
type: Research Paper
title: "TokenDance: Scaling Multi-Agent LLM Serving via Collective KV Cache Sharing"
description: Round-level cache sharing and sparse storage for synchronous all-gather agent workloads.
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2604.03143
tags: [multi-agent, kv-cache, serving, all-gather]
sources:
  - id: paper
    resource: https://arxiv.org/html/2604.03143v1
    title: "TokenDance, arXiv v1"
---

See the [full extracted-text review](../expanded/W7150785606.md) for chunk-level findings and coverage.

# Mechanism

TokenDance targets synchronous rounds in which a scheduler gathers agents' outputs and distributes the same blocks to multiple agents. A round-aware request interface exposes the shared blocks to the serving engine. The KV collector performs shared-block reuse collectively. A master cache plus block-sparse differences represents related agent caches, and an attention kernel reads the compressed representation without first creating a dense reconstructed cache.[^paper]

# Evidence

The preprint reports up to 2.7× more active agents within its service-level objective than vLLM with prefix caching, up to 17.5× less per-agent cache storage, and up to 1.9× faster prefill than per-request position-independent caching. Evaluation is on GenerativeAgents and AgentSociety workloads. The results are conditional on synchronized all-gather structure and suitable infrastructure. They do not establish equivalent gains for asynchronous agents or independent requests sent to an unmodified hosted service.[^paper]

# Relationship to KVComm

Both methods target shared text whose earlier context differs across agents. [KVComm](kvcomm.md) estimates cross-context offsets using anchors collected online. TokenDance exploits scheduler-level knowledge of the whole round and shares reuse and storage work collectively.[^paper]

# Outgoing references

See the [academic reference frontier](frontier.md#tokendance) for all bibliography entries.

[^paper]: TokenDance, arXiv v1, sections 3–6 and related work.
