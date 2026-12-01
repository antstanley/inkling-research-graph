---
type: document
title: "Router Operations"
resource: https://docs.nvidia.com/dynamo/v1.1.0/components/router/router-operations.md
description: Findings from the retrieved public document.
source_sha256: 5e4efff50cf232142a958189266cdecf3a95aad9f20bf23efb3cc7c68ac2a252
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s remote KV indexer handles hash-based overlap queries while each serving router or frontend ingests KV events and handles recovery locally. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/router-operations.md)
- In JetStream mode, Dynamo stores prefix blocks in NATS JetStream, saves snapshots in the NATS object store, and automatically restores prefix state when a replica starts. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/router/router-operations.md)
