---
type: document
title: "Native KV Offloading"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/native-kv-offloading.md
description: Findings from the retrieved public document.
source_sha256: 7095f43ace33000736f8b1647c3ddbe21b8c203282e161ec71491f2a05559efa
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- vLLM copies sealed GPU KV cache blocks into pinned CPU memory, and Dynamo can use CPU-tier prefix matches when selecting a worker. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/native-kv-offloading.md)
- The guide reports validating chunked offloading with 256-token CPU offload blocks and 16-token GPU blocks. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/native-kv-offloading.md)
