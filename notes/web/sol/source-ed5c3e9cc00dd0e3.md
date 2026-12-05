---
type: document
title: "KVBM Design"
resource: https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/kvbm-design.md
description: Findings from the retrieved public document.
source_sha256: f22d47ae5ebd4bf92d2a12f5bb06f557f55ed8f83dbf39e12ea44cba96726ec6
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's KV Block Manager tracks KV blocks across GPU memory, CPU memory, SSDs, and remote storage. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/kvbm-design.md)
- Workers exchange serialized layout metadata so each can reconstruct the other worker's KV block layout, including when tensor parallel configurations differ. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/kvbm-design.md)

## Extracted text segment 2

- Dropping a NIXL ownership handle automatically publishes a Remove event that deregisters the block and removes it from the remote registry. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/kvbm-design.md)
- External storage systems can subscribe to Dynamo’s KV block lifecycle events to track block registrations and removals. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/kvbm-design.md)
