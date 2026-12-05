---
type: document
title: "vLLM-Omni"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/diffusion/v-llm-omni.md
description: Findings from the retrieved public document.
source_sha256: f1f3644b977b9bd74cb1b48198f0eaad5f5d5587bda8a988cba471fc5a51f10f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s vLLM-Omni backend exposes text, image, video, and speech generation through OpenAI-compatible APIs. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/diffusion/v-llm-omni.md)
- The worker’s output modality setting controls which API endpoints it registers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/diffusion/v-llm-omni.md)

## Extracted text segment 2

- In Dynamo's disaggregated serving mode, each pipeline stage runs in a separate process on its own GPU. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/diffusion/v-llm-omni.md)
- The router forwards connector references unchanged, and each stage retrieves its inputs directly from the connector. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/diffusion/v-llm-omni.md)
