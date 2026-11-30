---
type: document
title: "Webhooks"
resource: https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/webhooks.md
description: Findings from the retrieved public document.
source_sha256: d7627f654882ced4c971f7a900454e3ca7f7a6446e91eeb6f8f2ae90dd723962
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo Operator uses validating admission webhooks to reject invalid custom resource configurations at the Kubernetes API server before persistence. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/webhooks.md)
- The Dynamo Operator supports three modes for managing webhook TLS certificates: built-in automation, cert-manager integration, and externally managed certificates. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/webhooks.md)

## Extracted text segment 2

- The cluster-wide operator skips validation in namespaces with active leases, leaving validation to the namespace-restricted operators. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/webhooks.md)
- When a namespace-restricted operator is deleted or becomes unhealthy, the cluster-wide operator resumes validation for that namespace after the lease expires. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/webhooks.md)
