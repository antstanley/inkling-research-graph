---
type: document
title: "KV Block Manager (KVBM)"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm.md
description: Findings from the retrieved public document.
source_sha256: f91e13342d0dce5d94eeac8a79bfd1eae3735345f989faf8560bfa0a0fe1f9c2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV Block Manager provides a shared memory layer for inference runtimes such as vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm.md)
- The documentation says offloading KV cache to CPU memory or storage is most effective when the cache exceeds GPU capacity and the benefits of reuse outweigh transfer costs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm.md)
