---
type: document
title: "Rolling Updates"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/rolling-update.md
description: Findings from the retrieved public document.
source_sha256: 94e5aeb75be3d3e024626c5c7dc7dfb3197a53ad3e4436a26ecd25f601295ac4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- For Kubernetes Deployment-backed DynamoGraphDeployments, the operator appends the worker specification hash to the new workers’ Dynamo namespace, keeping service discovery within each worker generation. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/rolling-update.md)
- Grove- and LWS-backed DynamoGraphDeployments use native rolling updates. Old and new workers share a Dynamo namespace, so the router can pair prefill and decode workers from different generations. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/rolling-update.md)

## Extracted text segment 2

- The worker hash spans all worker services, so changing one worker's pod template triggers a rolling update for all workers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/rolling-update.md)
- During a rolling update, DGD status combines replica and readiness counts across both worker generations. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/rolling-update.md)
