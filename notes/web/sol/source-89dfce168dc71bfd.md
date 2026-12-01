---
type: document
title: "Overall Architecture"
resource: https://docs.nvidia.com/dynamo/v1.1.0/design-docs/overall-architecture.md
description: Findings from the retrieved public document.
source_sha256: 372a8eea22dfb268f8473b168daf0f5d29893818f59c97e865eb283dc353614f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo separates prefill and decode so serving capacity can scale independently for each phase. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/overall-architecture.md)
- Dynamo's router selects workers using both worker load and overlap with cached key-value state. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/overall-architecture.md)
