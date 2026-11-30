---
type: document
title: "Service Discovery"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/service-discovery.md
description: Findings from the retrieved public document.
source_sha256: 7ff2523b4205b932880da807a54f018fabcd9894abf09de1d3427f44a46e5175
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s Kubernetes discovery backend lists a pod only when an EndpointSlice marks it ready and a corresponding DynamoWorkerMetadata resource exists. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/service-discovery.md)
- Dynamo’s etcd discovery backend requires an etcd cluster and uses the platform Helm chart to configure the connection. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/service-discovery.md)
