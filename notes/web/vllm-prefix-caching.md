---
type: document
title: vLLM automatic prefix caching
resource: https://docs.vllm.ai/en/latest/design/prefix_caching/
description: vLLM design reference for block reuse and cache isolation.
---

The design describes block identifiers derived from prefix context and block contents. Matching blocks can be reused across authorized requests. It also documents salting to scope cache reuse within a trust boundary and describes how vLLM allocates and evicts blocks. These are runtime design properties rather than measured characteristics of erisinky. [Publisher design documentation](https://docs.vllm.ai/en/latest/design/prefix_caching/)
