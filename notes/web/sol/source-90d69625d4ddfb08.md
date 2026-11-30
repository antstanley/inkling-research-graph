---
type: document
title: "KVBM Design"
resource: https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/kvbm-design.md
description: Findings from the retrieved public document.
source_sha256: e4289a6a09b548657fdb72c10fa26b96fe47e7f60134dab12428d168dc81202f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV Block Manager tracks KV blocks across four storage tiers: GPU memory, CPU memory, SSDs, and remote storage. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/kvbm-design.md)
- KVBM’s default block layout stores every layer of every block in a single contiguous memory region. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/kvbm-design.md)

## Extracted text segment 2

- Dropping a NIXL publication handle automatically emits a Remove event that deregisters the block and removes it from the remote registry. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/kvbm-design.md)
- External storage systems can subscribe to Dynamo KV block lifecycle events to track block usage and inform storage tiering. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/component-design/kvbm-design.md)
