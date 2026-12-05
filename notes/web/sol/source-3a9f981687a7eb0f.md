---
type: document
title: "KVBM"
resource: https://docs.nvidia.com/dynamo/v1.2.0/components/kvbm.md
description: Findings from the retrieved public document.
source_sha256: d28ddc715fb177f027e4aabcfcf0e32516fc44b30f6cbd80ac3fff3e8bd4f1fd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo KVBM manages and shares inference KV blocks across distributed environments and provides a write-through cache for vLLM and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/kvbm.md)
- The documentation identifies two conditions that favor offloading KV cache to CPU memory or storage. The cache exceeds GPU memory capacity, and the benefit of reuse outweighs the cost of transferring data. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/kvbm.md)
