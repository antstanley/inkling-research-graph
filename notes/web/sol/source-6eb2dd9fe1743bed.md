---
type: document
title: "vLLM-Omni"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/v-llm-omni.md
description: Findings from the retrieved public document.
source_sha256: aa2974a0c28adfc660f139725980899a29c6c4512fdaaa37dea44ef55b566b2f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s vLLM-Omni integration offers OpenAI-compatible APIs for generating images from text, videos from text or images, and speech from text. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/v-llm-omni.md)
- In Dynamo’s disaggregated serving mode, each pipeline stage runs in a separate process on a dedicated GPU, allowing stages to scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/v-llm-omni.md)

## Extracted text segment 2

- The router passes connector references between stages so workers can retrieve earlier outputs from shared memory. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/v-llm-omni.md)
- Each stage registers independently with Dynamo service discovery, and the router balances requests across replicas of that stage. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/v-llm/v-llm-omni.md)
