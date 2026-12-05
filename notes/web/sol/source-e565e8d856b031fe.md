---
type: document
title: "Deploying Dynamo on Kubernetes"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/kubernetes-deployment/deployment-guide/kubernetes-quickstart.md
description: Findings from the retrieved public document.
source_sha256: b2d6ef45a86ee26c7eff68721c84ba0972835de479f398f9e433fb5eb72f5ae4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses a logical namespace for component service discovery through etcd. A Kubernetes namespace can host multiple Dynamo namespaces. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/kubernetes-deployment/deployment-guide/kubernetes-quickstart.md)
- Dynamo profiles the model and writes an optimized DynamoGraphDeployment specification to the DynamoGraphDeploymentRequest status. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/kubernetes-deployment/deployment-guide/kubernetes-quickstart.md)
