---
type: document
title: "KVBM"
resource: https://docs.nvidia.com/dynamo/v1.0.0/components/kvbm.md
description: Findings from the retrieved public document.
source_sha256: 72fd417b72a2c904d7ae5475dea75dee223bf82aa9347cf6021b1b92783530aa
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV Block Manager provides a shared memory layer and write-through cache for inference runtimes such as vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/kvbm.md)
- The documentation says offloading KV cache to CPU memory or storage is most effective when the cache exceeds GPU capacity and reuse saves more work than data transfers cost. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/kvbm.md)
