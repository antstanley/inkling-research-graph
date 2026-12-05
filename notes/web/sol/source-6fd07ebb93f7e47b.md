---
type: document
title: "Service Discovery"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/service-discovery.md
description: Findings from the retrieved public document.
source_sha256: 1c12de97ba20ac02fd1a8719dccd2f847a522aa3062ce0732487cc8c0348631c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses service discovery so frontends, workers, and the planner can locate one another and learn their capabilities at runtime. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/service-discovery.md)
- With Kubernetes discovery, a Dynamo pod becomes discoverable only when an EndpointSlice marks it ready and a matching DynamoWorkerMetadata custom resource exists. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/service-discovery.md)
