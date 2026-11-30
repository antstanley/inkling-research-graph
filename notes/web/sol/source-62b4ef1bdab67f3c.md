---
type: document
title: "LLM Deployment using TensorRT-LLM"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/components/backends/tensor-rt-llm.md
description: Findings from the retrieved public document.
source_sha256: 11a2fd19a2db70194d2d50fd8eaf1445c47b60f5921604a00ee4eeaefcbea93d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In Dynamo disaggregated serving, separate workers handle decoding and prefill, and a unified frontend coordinates request routing. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/backends/tensor-rt-llm.md)
- In Dynamo's TensorRT-LLM backend, cancelling a request automatically stops it across all workers and frees compute for other requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/backends/tensor-rt-llm.md)

## Extracted text segment 2

- The TensorRT-LLM benchmarking guide covers recommended setups and script usage for performance sweeps across aggregated and disaggregated serving configurations. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/backends/tensor-rt-llm.md)
- The source says Dynamo's KV Block Manager integration with TensorRT-LLM can significantly reduce time to first token, especially in multi-turn conversations and repeated long-context requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/backends/tensor-rt-llm.md)
