---
type: document
title: "Router Design"
resource: https://docs.nvidia.com/dynamo/v1.0.0/design-docs/component-design/router-design.md
description: Findings from the retrieved public document.
source_sha256: 6a9dc8f929bac5750eb19dfdf2d69002f367690ede7c853e69cf7fb01205a809
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV Router ranks workers using a cost that adds weighted prefill blocks to estimated decode blocks. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/component-design/router-design.md)
- Dynamo’s KVIndexer uses a prefix tree to track cached blocks across workers and count cache matches for each worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/component-design/router-design.md)

## Extracted text segment 2

- Workers assign increasing IDs to their events so the router can detect gaps and recover missing events from the originating worker's local indexer. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/component-design/router-design.md)
- Each router replica predicts active block usage locally and shares those predictions with other replicas through NATS Core. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/component-design/router-design.md)
