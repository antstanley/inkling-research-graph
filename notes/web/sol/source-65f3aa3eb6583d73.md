---
type: document
title: "KV Block Manager"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/overview.md
description: Findings from the retrieved public document.
source_sha256: 8dd43abb82cf618ddb10e8c556a03388be45b5483906e784f22fa6d3a696a737
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV Block Manager allocates, manages, and shares key-value memory blocks across distributed inference environments. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/overview.md)
- The block manager integrates with NIXL to register, share, and access memory blocks remotely over RDMA or NVLink. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/overview.md)
