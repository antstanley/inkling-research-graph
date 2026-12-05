---
type: document
title: "KVBM"
resource: https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm.md
description: Findings from the retrieved public document.
source_sha256: 0b11bb37a737410ea6b86449280cb9693c512bddde25a01002fac8f6c43889d7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV Block Manager provides a shared memory layer and write-through cache for inference runtimes such as vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm.md)
- The documentation describes CPU or storage offloading as most effective when the KV cache exceeds GPU memory and the benefit of reuse outweighs data transfer overhead. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/components/kvbm.md)
