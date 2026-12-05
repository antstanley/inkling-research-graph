---
type: document
title: "Working with Dynamo Kubernetes Operator"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/kubernetes-deployment/deployment-guide/dynamo-operator.md
description: Findings from the retrieved public document.
source_sha256: 500f3bd084f215e67d728300dc6350ed419c8d43dcf98d83f502272ee5a180b9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo Kubernetes operator reconciles custom resources by creating or updating Kubernetes resources to match the declared specification. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/kubernetes-deployment/deployment-guide/dynamo-operator.md)
- In hybrid mode, the cluster-wide Dynamo operator uses lease markers to identify namespaces managed by namespace-scoped operators and skips those namespaces. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/kubernetes-deployment/deployment-guide/dynamo-operator.md)
