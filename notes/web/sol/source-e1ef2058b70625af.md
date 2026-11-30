---
type: document
title: "KVBM components"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/design-deep-dive.md
description: Findings from the retrieved public document.
source_sha256: cf65767d59431e7ec8e2da8fe0ccbb517633b174e36eb1f43edafe7bbe9734b2
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's KV Block Manager tracks KV blocks across GPU memory, CPU memory, SSDs, and remote storage. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/design-deep-dive.md)
- Dynamo emits a StoreEvent when a KV block is registered and a RemoveEvent when it is released or evicted. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/design-deep-dive.md)

## Extracted text segment 2

- Dynamo’s Event Plane broadcasts KV block lifecycle events asynchronously over NATS so external storage providers can subscribe. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/design-deep-dive.md)
- Storage providers can use store and remove events to update a local index that tracks which KV blocks are live and where they are stored. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/design-deep-dive.md)
