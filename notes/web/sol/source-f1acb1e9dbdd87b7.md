---
type: document
title: "KVBM Design"
resource: https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/kvbm-design.md
description: Findings from the retrieved public document.
source_sha256: 62d6fd1cfd2d957bb724e736c908bbd27c8e7d398985b1aba94ec0d6b4f362d4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV Block Manager tracks cache blocks across GPU memory, CPU memory, SSDs, and remote storage. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/kvbm-design.md)
- Workers exchange serialized layout metadata so they can interpret remote KV blocks when their tensor parallel configurations differ. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/kvbm-design.md)

## Extracted text segment 2

- Dropping a NIXL PublishHandle triggers a Remove event that deregisters the block from NIXL and removes it from the remote registry. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/kvbm-design.md)
- External storage providers can subscribe to KV block lifecycle events to track block registrations and removals. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/design-docs/component-design/kvbm-design.md)
