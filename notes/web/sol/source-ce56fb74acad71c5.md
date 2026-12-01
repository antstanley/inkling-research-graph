---
type: document
title: "Snapshot"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/snapshot.md
description: Findings from the retrieved public document.
source_sha256: 2df01ab6911cbbf5d9a923d97f433879ec4be81024132b8e19ed50fd8827d26a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Snapshot speeds up GPU worker startup on Kubernetes by saving an initialized worker's state and restoring later workers from that checkpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/snapshot.md)
- In Auto mode, the Dynamo operator hashes the checkpoint identity and reuses an existing checkpoint with a matching identity. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/snapshot.md)

## Extracted text segment 2

- The DynamoCheckpoint resource lets operators manage the checkpoint lifecycle independently of a DynamoGraphDeployment. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/snapshot.md)
- A snapshot reaches Ready only after snapshot-agent confirms its checkpoint contents. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/snapshot.md)
