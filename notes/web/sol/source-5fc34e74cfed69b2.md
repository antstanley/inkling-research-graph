---
type: document
title: "Webhooks"
resource: https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/webhooks.md
description: Findings from the retrieved public document.
source_sha256: 27ad9c1759d0d66554632ad5c0282dfea5dbaa58f47b113ba43f89725fae795a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo Operator applies defaults and transformations to custom resources before validating them. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/webhooks.md)
- The Dynamo Operator's built-in certificate controller checks certificate validity and renews certificates before expiration. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/webhooks.md)

## Extracted text segment 2

- The cluster-wide operator defers validation to the namespace-restricted operator while that namespace has an active Lease. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/webhooks.md)
- The cluster-wide operator automatically takes over validation for the namespace when its Lease expires. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/webhooks.md)
