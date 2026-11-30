---
type: document
title: "TensorRT-LLM Configuration (DynamoTrtllmConfig)"
resource: https://docs.nvidia.com/dynamo/dev/reference/backends/tensor-rt-llm-configuration.md
description: Findings from the retrieved public document.
source_sha256: fba2cf1a8e940ad18b2188180eb573ce46eff405b552f69c77eeb52cb65ce91c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo exposes each TensorRT-LLM configuration field through a command-line flag and an environment variable. The flag takes priority when both are set. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/tensor-rt-llm-configuration.md)
- Publishing KV cache events to the Dynamo KV router enables cache-aware routing and KV transfer between disaggregated workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/tensor-rt-llm-configuration.md)

## Extracted text segment 2

- TeaCache accelerates diffusion generation by storing transformer hidden states and reusing them across timesteps. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/tensor-rt-llm-configuration.md)
- Dynamic weight quantization converts BF16 weights as the diffusion model loads. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/tensor-rt-llm-configuration.md)
