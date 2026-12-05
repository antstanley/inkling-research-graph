---
type: document
title: "vLLM-Omni"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/v-llm-omni.md
description: Findings from the retrieved public document.
source_sha256: 9bb68c01b73a9c790153b95fe83fc43f5d1de3bf87653555ea3a85cfcb1fb175
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo uses the vLLM-Omni backend to generate text, images, video, and synthesized speech through OpenAI-compatible endpoints. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/v-llm-omni.md)
- Dynamo stores generated images, videos, and audio through fsspec, with support for local filesystems, S3, GCS, and Azure Blob. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/v-llm-omni.md)

## Extracted text segment 2

- In Dynamo's disaggregated serving mode, each pipeline stage runs in its own process on a dedicated GPU. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/v-llm-omni.md)
- The router forwards connector references between stages, and each stage retrieves its input data directly from the connector. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/v-llm/v-llm-omni.md)
