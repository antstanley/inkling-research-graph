---
type: document
title: "Autoscaling"
resource: https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/autoscaling.md
description: Findings from the retrieved public document.
source_sha256: e15eb4d26a9e2d5ecda44e1d6d7b13e3e7053a28a1c6a508f139a8b6012ef335
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo scaling adapter controller propagates replica count changes to the corresponding service in the DynamoGraphDeployment. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/autoscaling.md)
- Dynamo Planner uses profiling data to estimate how many replicas are needed. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/autoscaling.md)

## Extracted text segment 2

- KEDA creates and manages a Kubernetes HorizontalPodAutoscaler for the target defined in a ScaledObject. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/autoscaling.md)
- The queue-depth example configures KEDA to scale up the decode service when the Prometheus metric exceeds 10 queued requests. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/autoscaling.md)
