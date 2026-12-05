---
type: document
title: "Deploying Dynamo on Kubernetes"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/deployment-guide.md
description: Findings from the retrieved public document.
source_sha256: 889c32363cda35c5b8a4aa506cac747aaa856362db6434b9fd48d0aaac7cc940
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A single Kubernetes namespace can host multiple Dynamo namespaces, which Dynamo components use for service discovery. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/deployment-guide.md)
- A DynamoGraphDeploymentRequest triggers automatic profiling and generates a DynamoGraphDeployment specification in its status. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/deployment-guide.md)
