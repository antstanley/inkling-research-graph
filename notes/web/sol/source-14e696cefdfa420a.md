---
type: document
title: "Snapshot"
resource: https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/snapshot.md
description: Findings from the retrieved public document.
source_sha256: c77d8a74be06252177743cbdfb4802cb5860e128b8a5cdb7837c17c0a493e8d2
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Snapshot speeds up GPU application startup in Kubernetes by saving initialized application state and restoring it on demand. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/snapshot.md)
- In Auto mode, the Dynamo operator uses a checkpoint identity hash to find a matching checkpoint and creates one when no match exists. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/snapshot.md)

## Extracted text segment 2

- Dynamo Snapshot supports checkpointing and restoring LLM decode and prefill workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/snapshot.md)
- The checkpoint operator automatically reuses a checkpoint in Auto mode when its identity and snapshot-hash label match. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/snapshot.md)
