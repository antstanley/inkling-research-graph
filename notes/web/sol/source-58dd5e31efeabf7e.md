---
type: document
title: "Running KVBM in TensorRT-LLM"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/kvbm-in-trtllm.md
description: Findings from the retrieved public document.
source_sha256: 5381e1a1abdadd89b4afce5849b54d971c4885dce926426849f473a906e65a6d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide describes how the KV Block Manager manages and offloads the KV cache in TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/kvbm-in-trtllm.md)
- When disk offloading is enabled, the default filter moves KV blocks from CPU memory to disk once their frequency score reaches at least two. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/kvbm-in-trtllm.md)
