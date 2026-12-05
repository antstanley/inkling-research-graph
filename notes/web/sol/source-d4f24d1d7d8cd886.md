---
type: document
title: "vLLM"
resource: https://docs.nvidia.com/dynamo/v1.0.1/backends/v-llm.md
description: Findings from the retrieved public document.
source_sha256: d0b7a094e8f3ffaee1ecf18c0ae7a323e507c244bb796c8cc65703e3ca0efd23
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo integrates vLLM engines into its distributed runtime and preserves compatibility with vLLM’s native engine arguments. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/v-llm.md)
- Dynamo’s vLLM integration can run prefill and decode separately and transfer key-value cache data between them using NIXL. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/v-llm.md)
