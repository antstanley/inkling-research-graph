---
type: document
title: "KVBM components"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/design-deep-dive.md
description: Findings from the retrieved public document.
source_sha256: 5e01c1cdc3743f7ffaf8cb125685a47e6e266ccd05289c2d64a9021483cb4f5c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV block manager tracks blocks across GPU memory, CPU memory within and across nodes, local or pooled SSDs, and remote storage. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/design-deep-dive.md)
- Dynamo workers exchange serialized memory layouts so NIXL can locate remote KV blocks when workers use different tensor parallel configurations. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/design-deep-dive.md)

## Extracted text segment 2

- Dynamo’s Event Plane broadcasts KV block lifecycle events asynchronously over NATS so external storage providers can track blocks independently of the inference runtime. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/design-deep-dive.md)
- Storage providers can use store and remove events to maintain an index of live KV blocks and their storage locations. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/design-deep-dive.md)
