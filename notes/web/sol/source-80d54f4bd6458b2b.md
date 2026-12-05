---
type: document
title: "KVBM Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm/kvbm-guide.md
description: Findings from the retrieved public document.
source_sha256: 05285c1eb49e4ef1cfe4cbd14c06eb287ff12c4d150b0edd635185d65e509b53
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's KV Block Manager provides a shared memory layer and a write-through cache for inference frameworks such as vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm/kvbm-guide.md)
- In disaggregated serving, prefill and decode run on separate workers, and KVBM offloads the KV cache on the prefill worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm/kvbm-guide.md)

## Extracted text segment 2

- KVBM uses NVTX annotations on its top-level KV Connector APIs. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm/kvbm-guide.md)
- The Nsight Systems example waits 30 seconds before starting a 60-second profiling capture. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm/kvbm-guide.md)
