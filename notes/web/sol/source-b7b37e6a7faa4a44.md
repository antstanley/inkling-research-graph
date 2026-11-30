---
type: document
title: "KVBM Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-offloading.md
description: Findings from the retrieved public document.
source_sha256: 05285c1eb49e4ef1cfe4cbd14c06eb287ff12c4d150b0edd635185d65e509b53
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's KV Block Manager provides a shared memory layer and a write-through cache for inference frameworks such as vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-offloading.md)
- In disaggregated serving, prefill and decode run on separate workers, and KVBM offloads the KV cache on the prefill worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-offloading.md)

## Extracted text segment 2

- KVBM adds NVTX annotations to its top-level KV Connector APIs for performance profiling. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-offloading.md)
- The source’s Nsight Systems profiling example starts capture after a 30-second delay. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/kv-cache-offloading.md)
