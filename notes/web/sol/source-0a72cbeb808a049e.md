---
type: document
title: "KVBM Guide"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-offloading.md
description: Findings from the retrieved public document.
source_sha256: cf0466a4d7d84dfd818c178c1f6b5b136a63a7f50471fa92186273e78cc66bee
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV Block Manager provides a shared memory layer with write-through caching for inference frameworks such as vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-offloading.md)
- In disaggregated serving, KVBM offloads the KV cache on the prefill worker while decoding runs on a separate worker. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-offloading.md)

## Extracted text segment 2

- The troubleshooting guide attributes weak time-to-first-token performance with KVBM to too few prefix cache hits to reuse offloaded KV blocks. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-offloading.md)
- KVBM provides NVTX annotations on top-level KV Connector APIs for profiling with Nsight Systems. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-offloading.md)
