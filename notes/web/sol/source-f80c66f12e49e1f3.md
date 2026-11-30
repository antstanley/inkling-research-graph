---
type: document
title: "vLLM Multimodal"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/vllm-multimodal.md
description: Findings from the retrieved public document.
source_sha256: 0b942d13c7f1fbb00e194f5f44b3a5b2c1cf74af549afc2f78c0f393a28448b5
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dynamo’s vLLM backend supports image and video inference for vision-language models. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/vllm-multimodal.md)
- Both multimodal KV-routing paths share a media identity between the router and vLLM so requests can go to workers that already cache the relevant KV blocks. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/vllm-multimodal.md)

## Extracted text segment 2

- Dynamo supports UUID-only cache reuse for images. Audio and video requests still require a media URL when they include a UUID. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/vllm-multimodal.md)
- In aggregated serving, the cache fill and reuse requests must reach the same worker because both caches are local to its vLLM engine. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/vllm-multimodal.md)

## Extracted text segment 3

- In disaggregated serving, a hit in the prefill worker's CPU embedding cache bypasses the encode worker. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/vllm-multimodal.md)
- Multimodal workers can load and unload LoRA adapters at runtime through the management API. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/vllm-multimodal.md)
