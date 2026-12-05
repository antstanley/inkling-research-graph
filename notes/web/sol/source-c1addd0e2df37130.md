---
type: document
title: "Snapshot"
resource: https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/snapshot.md
description: Findings from the retrieved public document.
source_sha256: bed79f533dae98afc57c44629313f0642b41cc91d839476bb2cdf2e70cdb7fac
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Snapshot speeds up GPU application startup in Kubernetes by restoring new workers from a saved checkpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/snapshot.md)
- NVIDIA's documentation says restore time varies with storage bandwidth, GPU model, and whether the restore stays on the same node. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/snapshot.md)

## Extracted text segment 2

- The checkpoint and restore feature supports LLM decode and prefill workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/snapshot.md)
- A checkpoint enters the Ready state only after the snapshot agent verifies its contents. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/snapshot.md)
