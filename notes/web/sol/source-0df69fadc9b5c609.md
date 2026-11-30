---
type: document
title: "Platform-level values.yaml"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/webhooks.md
description: Findings from the retrieved public document.
source_sha256: c53d4744496bce88960261185873feaa147564e6055abf00d003fdb4f8d4b199
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo Operator uses Kubernetes admission webhooks to reject invalid custom resource configurations at the API server before they are stored. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/webhooks.md)
- When admission webhooks are disabled, Dynamo Operator controllers validate resources during reconciliation. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/webhooks.md)

## Extracted text segment 2

- The operator uses deployment-specific webhook configuration names so multiple configurations can coexist without naming conflicts. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/webhooks.md)
- When a namespace-restricted operator is deleted or becomes unhealthy, the cluster-wide operator takes over validation for that namespace after the lease expires. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/webhooks.md)
