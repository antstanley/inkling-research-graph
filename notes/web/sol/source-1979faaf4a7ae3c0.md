---
type: document
title: "LLM Deployment using TensorRT-LLM"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/tensor-rt-llm.md
description: Findings from the retrieved public document.
source_sha256: 7476d5db5ac0074ea91bf5d0efc3f0ffee1f308b783f48bf07e4523100a4f9bc
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The directory provides examples and reference implementations for deploying large language models with TensorRT-LLM in multiple configurations. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/tensor-rt-llm.md)
- Disaggregated serving routes requests to the prefill worker to maximize reuse of the KV cache. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/tensor-rt-llm.md)

## Extracted text segment 2

- The TensorRT-LLM benchmark guide covers both aggregated and disaggregated serving configurations. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/tensor-rt-llm.md)
- The source reports that integrating Dynamo KV Block Manager with TensorRT-LLM can reduce time to first token, especially for multi-turn conversations and repeated long-context requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/backends/tensor-rt-llm.md)
