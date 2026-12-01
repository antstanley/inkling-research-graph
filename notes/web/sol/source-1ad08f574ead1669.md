---
type: document
title: "Snapshot"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/snapshot.md
description: Findings from the retrieved public document.
source_sha256: 09cda36a90cc128a1aa44d1e6149297a5573dd958de1fdcd9b2ab98569569dbc
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Snapshot speeds up GPU worker startup in Kubernetes by restoring initialized worker state from a saved checkpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/snapshot.md)
- The Dynamo documentation says checkpoint restore time depends on storage bandwidth, GPU model, and whether the restore stays on the same node. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/snapshot.md)

## Extracted text segment 2

- The Dynamo operator manages the checkpoint lifecycle through the DynamoCheckpoint resource. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/snapshot.md)
- A snapshot reaches Ready only after the snapshot-agent verifies the checkpoint contents. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/snapshot.md)
