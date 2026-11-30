---
type: document
title: "Deploying Dynamo on Kubernetes"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/deployment-guide/kubernetes-quickstart.md
description: Findings from the retrieved public document.
source_sha256: 5194ccba414510f785f345374108c12d6067886a67ddcb5939042617c225f307
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Kubernetes namespace and Dynamo namespace are independent. One Kubernetes namespace can contain several Dynamo namespaces. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/deployment-guide/kubernetes-quickstart.md)
- DynamoGraphDeploymentRequest accepts a model, backend, and latency targets. Dynamo handles profiling and writes the resulting DynamoGraphDeployment specification to the request status. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/deployment-guide/kubernetes-quickstart.md)
