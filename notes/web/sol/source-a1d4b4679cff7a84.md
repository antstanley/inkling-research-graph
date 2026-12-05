---
type: document
title: "Router Operations"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/router/router-operations.md
description: Findings from the retrieved public document.
source_sha256: 18fe38d8b7c3409380aff502d73de3f293fb39e1b62ccb92329df0a9b3e115ee
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo-native remote indexer consumers query cache overlap by hash. The serving routers or frontends continue to ingest KV events and handle recovery locally. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/router-operations.md)
- Dynamo's JetStream mode preserves cached prefix state across router restarts using JetStream events and NATS object store snapshots. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/router-operations.md)
