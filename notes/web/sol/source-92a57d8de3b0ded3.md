---
type: document
title: "KVBM Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm/kvbm-guide.md
description: Findings from the retrieved public document.
source_sha256: cb97f61c892dd8371c1094db3e8eeae39694cedbb0f6ffa50c68311887f0e005
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's KV Block Manager allocates and manages key-value blocks for inference, supports remote sharing, and provides a write-through cache for vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm/kvbm-guide.md)
- In disaggregated serving, prefill and decode run on separate workers, with KVBM offloading the KV cache on the prefill worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm/kvbm-guide.md)

## Extracted text segment 2

- The guide identifies too few prefix cache hits to reuse offloaded KV blocks as a cause of limited time-to-first-token gains. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm/kvbm-guide.md)
- KVBM includes NVTX annotations on its top-level KV Connector APIs for performance profiling with Nsight Systems. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm/kvbm-guide.md)
