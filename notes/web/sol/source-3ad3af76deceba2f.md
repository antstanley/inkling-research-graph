---
type: document
title: "Service Discovery"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/service-discovery.md
description: Findings from the retrieved public document.
source_sha256: 6a218d36987e1add8b0a73b351b4a643896667cee3871b09b52c34cd371cb2d7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's Kubernetes discovery backend requires a pod to be ready in an EndpointSlice and have a matching DynamoWorkerMetadata resource before other components can discover it. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/service-discovery.md)
- Dynamo's etcd discovery backend depends on an available etcd cluster, with connection settings configured through the platform Helm chart. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/service-discovery.md)
