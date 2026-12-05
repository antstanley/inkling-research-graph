---
type: document
title: "1. Install cluster-wide operator (production, v1.0.0)"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/dynamo-operator.md
description: Findings from the retrieved public document.
source_sha256: 22aac87e726c27ae5ba71234de4647780b26076b833ff18d9a6eb857d6a49b89
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo operator reconciles custom resources by creating or updating Kubernetes resources to match the declared specification. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/dynamo-operator.md)
- In hybrid mode, the cluster-wide Dynamo operator uses lease markers to detect and skip namespaces managed by namespace-scoped operators. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/dynamo-operator.md)
