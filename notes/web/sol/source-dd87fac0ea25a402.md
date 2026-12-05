---
type: document
title: "Autoscaling"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/autoscaling.md
description: Findings from the retrieved public document.
source_sha256: 6145f208d461e2b3cf004272d62d0e4b7238394ebd2d6082121badd212a8c150
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The scaling adapter controller propagates replica count changes to the corresponding DynamoGraphDeployment service. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/autoscaling.md)
- Dynamo Planner uses profiling data to estimate how many replicas are needed. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/autoscaling.md)

## Extracted text segment 2

- Dynamo measures frontend queue depth by summing requests in the preprocess, route, and dispatch stages that are still waiting for their first token. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/autoscaling.md)
- KEDA creates and manages a Kubernetes Horizontal Pod Autoscaler for the scaling target defined in a ScaledObject. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/autoscaling.md)
