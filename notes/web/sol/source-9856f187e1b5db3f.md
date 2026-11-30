---
type: document
title: "Service Discovery"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/deployment-guide/service-discovery.md
description: Findings from the retrieved public document.
source_sha256: e75eec22a59bdf17a62295ba693d3c4141046a4f8d1eb7da48cfad7478d89037
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s Kubernetes discovery backend lists a pod only when an EndpointSlice marks it ready and a matching DynamoWorkerMetadata custom resource exists. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/deployment-guide/service-discovery.md)
- Dynamo derives each pod’s instance ID from a hash of its name so EndpointSlices and custom resources can be correlated consistently. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/deployment-guide/service-discovery.md)
