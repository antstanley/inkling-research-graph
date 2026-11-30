---
type: document
title: "KVBM components"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/design-deep-dive.md
description: Findings from the retrieved public document.
source_sha256: f57eda840ab24d55a7ca22bfe6f58b6759d3be137f91e2c9790e8dda13acdad4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's KV block manager tracks blocks across GPU memory, CPU memory, SSDs, and remote storage, and provides a common lifecycle API for these tiers. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/design-deep-dive.md)
- Dynamo's event plane publishes StoreEvent when a KV block is registered and RemoveEvent when it is released or evicted. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/design-deep-dive.md)

## Extracted text segment 2

- Dynamo’s Event Plane publishes KV block lifecycle events asynchronously over NATS for external storage subscribers. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/design-deep-dive.md)
- Storage providers can use lifecycle events to maintain an index of live KV blocks and their storage locations. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/design-deep-dive.md)
