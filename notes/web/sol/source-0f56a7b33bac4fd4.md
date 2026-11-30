---
type: document
title: "KVBM"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm.md
description: Findings from the retrieved public document.
source_sha256: c88e07f77e0e531ae14b8858efa65a58ac1f07c9105cc3bf3d2a5d6dfa66a8bd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV Block Manager provides a shared memory layer and write-through cache for inference runtimes such as vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm.md)
- The documentation says offloading KV cache to CPU memory or storage is most effective when the cache exceeds GPU memory and the benefits of reuse outweigh transfer costs. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/kvbm.md)
