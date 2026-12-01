---
type: document
title: "KVBM Design"
resource: https://docs.nvidia.com/dynamo/v1.1.0/design-docs/component-design/kvbm-design.md
description: Findings from the retrieved public document.
source_sha256: b527c440de3a29c2c8ba39d8e827af1c16938086a630f78d474f65e330289a2d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV Block Manager tracks KV blocks across GPU memory, CPU memory, SSDs, and remote storage. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/component-design/kvbm-design.md)
- After registering memory with NIXL, workers exchange serialized layout metadata so each can reconstruct the other worker’s block layout. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/component-design/kvbm-design.md)

## Extracted text segment 2

- Dropping a NIXL publish handle automatically emits a Remove event that deregisters the block and removes it from the remote block registry. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/component-design/kvbm-design.md)
- Dynamo's event plane supports NATS and ZMQ and lets external storage providers subscribe to KV block lifecycle events. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/component-design/kvbm-design.md)
