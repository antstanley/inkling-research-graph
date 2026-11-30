---
type: document
title: "High Level Architecture"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/overall-architecture.md
description: Findings from the retrieved public document.
source_sha256: 43171d95e92d1b3392e5a98bf02da4e86d13d73846d98514fa3f20822e7ff05b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo routes language model requests to workers based on KV cache hit rate while maintaining load balance. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/overall-architecture.md)
- NVIDIA reports that separating prefill and decode for Llama 70B improved throughput per GPU by 30% on a single node. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/overall-architecture.md)
