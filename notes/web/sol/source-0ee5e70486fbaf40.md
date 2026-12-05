---
type: document
title: "Rolling Updates"
resource: https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/rolling-update.md
description: Findings from the retrieved public document.
source_sha256: 09f95b17c33c0ca6ccdd16365950c5e41aea2384643dcb4c78ffe935059fc88d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Grove and LWS use their underlying resources’ native rolling updates, and old and new workers share a Dynamo namespace during the transition. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/rolling-update.md)
- For Kubernetes Deployment-backed DynamoGraphDeployments, the operator appends the worker spec hash to the new workers’ Dynamo namespace to isolate service discovery by generation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/rolling-update.md)

## Extracted text segment 2

- The rolling update mechanism uses a shared hash across all worker services, so changing one worker's pod template triggers an update for every worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/rolling-update.md)
- During a rolling update, DGD status combines information from both the old and new worker DCDs. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/rolling-update.md)
