---
type: document
title: "Routing Concepts"
resource: https://docs.nvidia.com/dynamo/v1.1.0/components/router/routing-concepts.md
description: Findings from the retrieved public document.
source_sha256: b511201d4290d3ae3db915cf5e95fe3b7152353b38ac6320343bc9b2381ed062
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV cache router scores each worker by adding its estimated decode blocks to its weighted prefill blocks. Cached blocks reduce the amount of prefill work. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/routing-concepts.md)
- For endpoints shared by CPU and non-CPU workers, Dynamo's device-aware routing compares load normalized by group capacity, then selects the least-loaded worker in the chosen group. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/routing-concepts.md)
