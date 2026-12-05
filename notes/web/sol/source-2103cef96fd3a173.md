---
type: document
title: "LLM Deployment using vLLM"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/v-llm.md
description: Findings from the retrieved public document.
source_sha256: 3c43b12779a0d8f50d4b4cbc857c0e2ab153c61359575faab372f907c3f79b69
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo integrates with vLLM through native KV cache events, NIXL transfers, and metric reporting to support KV-aware routing and separate prefill and decode serving. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/v-llm.md)
- The documentation states that Dynamo automatically cancels a canceled request across all workers, freeing compute resources for other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/v-llm.md)
