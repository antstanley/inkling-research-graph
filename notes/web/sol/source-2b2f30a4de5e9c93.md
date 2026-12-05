---
type: document
title: "Webhooks"
resource: https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/webhooks.md
description: Findings from the retrieved public document.
source_sha256: 272f1ede15b4bfc2899ffe5c86192eba6042ad05629fc37b07237dacb9608d6d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo Operator applies defaults to custom resources before validating them during Kubernetes admission. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/webhooks.md)
- By default, the Dynamo Operator manages webhook TLS certificates through a built-in controller that renews them before expiration. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/webhooks.md)

## Extracted text segment 2

- The cluster-wide operator resumes validation in a namespace when the namespace-restricted operator's lease expires. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/webhooks.md)
- Webhook configuration names vary by deployment mode so that multiple configurations can coexist without naming conflicts. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/webhooks.md)
