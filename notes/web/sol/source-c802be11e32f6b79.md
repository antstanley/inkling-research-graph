---
type: document
title: "Examples"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/examples.md
description: Findings from the retrieved public document.
source_sha256: 4ac26d65da5ceb527a5a6858b2c5daeae823fdf427ba2b5a7f8396a567f09271
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In the aggregated vLLM deployment, one worker handles both prefill and decode. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/examples.md)
- The disaggregated vLLM deployment uses separate prefill and decode workers and transfers KV cache data between them through NIXL. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/examples.md)
