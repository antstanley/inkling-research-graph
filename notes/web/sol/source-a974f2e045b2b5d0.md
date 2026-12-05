---
type: document
title: "Global Discovery Service Registration Storage"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/global-discovery-service-storage-experimental.md
description: Findings from the retrieved public document.
source_sha256: 73ccc952240e9c4ac64d52966f74f6ffb9b8789524420b80d838e57d30ca432c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- DynamoDB preserves pool registrations across service restarts and lets multiple Global Discovery Service replicas share a registration table. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/global-discovery-service-storage-experimental.md)
- During a DynamoDB outage, the service lists pools from its last successful table read, marks the list incomplete, and drops pools as their leases expire. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/global-discovery-service-storage-experimental.md)

## Extracted text segment 2

- A pool registered through one replica becomes visible to the other replicas when they next read the DynamoDB table. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/global-discovery-service-storage-experimental.md)
- The source says the DynamoDB table uses a single partition key and is sized for tens to hundreds of pools. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/global-discovery-service-storage-experimental.md)
