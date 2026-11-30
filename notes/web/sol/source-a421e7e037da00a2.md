---
type: document
title: "Rolling Updates"
resource: https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/rolling-update.md
description: Findings from the retrieved public document.
source_sha256: b7c11d7274ac8a81f61bec22c3e5eafc83eea4db7b109782015bc7193abf3ff8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- During rolling updates on Grove and LWS, old and new workers share a Dynamo namespace, allowing the router to pair prefill and decode workers from different versions. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/rolling-update.md)
- For DynamoGraphDeployments backed by Kubernetes Deployments, the operator appends the worker spec hash to the new workers’ Dynamo namespace to prevent discovery across versions. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/rolling-update.md)

## Extracted text segment 2

- The operator uses a shared hash for all worker services, so a change to any worker's pod template triggers a rolling update for all workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/rolling-update.md)
- During a rolling update, DGD status combines total and ready replica counts across both worker generations and counts only new replicas as updated. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/rolling-update.md)
