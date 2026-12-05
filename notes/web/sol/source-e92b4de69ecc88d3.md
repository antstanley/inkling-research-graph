---
type: document
title: "Reference Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/reference-guide.md
description: Findings from the retrieved public document.
source_sha256: 936aecd3ebb5a35feaceb22426ffb1ad91848e74c43aca1af2d327ff9e167e91
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo passes vLLM engine arguments directly to vLLM's native parser and adds its own options for disaggregation, KV transfer, and prompt embeddings. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/reference-guide.md)
- Dynamo propagates request cancellation across all workers to release compute resources when a user cancels a request. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/reference-guide.md)
