---
type: document
title: "DynamoComponentDeployment (DCD) Reference"
resource: https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md
description: Findings from the retrieved public document.
source_sha256: 37193434db01a32c7a39b7cd3fd8d3cae48c20f1e83b62df2f054acb5da1a845
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A DynamoComponentDeployment defines a single component in a Dynamo inference graph, such as a frontend, worker, or planner. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)
- For a DynamoGraphDeployment, the operator creates a child DynamoComponentDeployment for each component in the graph specification. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)

## Extracted text segment 2

- For a DGD with a single LPX component, the replica count represents complete engine replicas. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)
- The operator creates a headless service for endpoint discovery when the component specifies a model reference. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)

## Extracted text segment 3

- The Dynamo operator configures backend-specific mount paths and environment variables for the PVC-backed compilation cache. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)
- The Dynamo operator uses the resolved runtime version to select feature gates that control how it renders the component's PodSpec. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)

## Extracted text segment 4

- The GPU Memory Service uses Dynamic Resource Allocation to manage GPU access for its clients. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)
- Active-passive GPU failover lets the standby engine acquire the lock when the active engine fails. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/dynamo-component-deployment.md)
