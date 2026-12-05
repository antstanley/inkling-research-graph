---
type: document
title: "Router Operations"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/router/router-operations.md
description: Findings from the retrieved public document.
source_sha256: a134ad81d179494f579938c676cf89d6717bb3db546ea0edc1753771a62bca69
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV router uses a radix tree to track which prefix blocks each worker has cached. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/router-operations.md)
- Dynamo router replicas share active block state over NATS Core when replica synchronization is enabled. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/router-operations.md)
