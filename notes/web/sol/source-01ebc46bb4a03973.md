---
type: document
title: "Snapshot"
resource: https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/snapshot.md
description: Findings from the retrieved public document.
source_sha256: a80a3f2f7fa555b02b47f010a5b71f41e99fddd4ae906ad33e27fdaa84d5aa09
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Snapshot speeds up GPU application startup in Kubernetes by saving initialized application state and restoring it on demand. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/snapshot.md)
- The documentation reports about one minute for a cold start and about 10 seconds when restoring from a checkpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/snapshot.md)

## Extracted text segment 2

- Dynamo Snapshot supports checkpoint and restore for LLM decode and prefill workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/snapshot.md)
- The checkpoint status records the time when the checkpoint becomes ready. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/snapshot.md)
