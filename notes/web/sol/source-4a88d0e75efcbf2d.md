---
type: document
title: "Examples"
resource: https://docs.nvidia.com/dynamo/v1.1.0/backends/v-llm/examples.md
description: Findings from the retrieved public document.
source_sha256: 56503f9430f6731450b10588356cbc949f014c51c87940b846124ea9133ea2e7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In Dynamo's aggregated vLLM serving example, one worker performs both prefill and decoding. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/v-llm/examples.md)
- Dynamo's disaggregated vLLM serving example assigns prefill and decoding to separate workers and uses NIXL to transfer the KV cache between them. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/v-llm/examples.md)
