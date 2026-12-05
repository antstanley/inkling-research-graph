---
type: document
title: "Webhooks"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/webhooks.md
description: Findings from the retrieved public document.
source_sha256: ce772165be0a73a93e4133642e2c7312886123910a92743538482bc7fda2571a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo Operator applies defaults and transformations through mutating webhooks before validating the resulting custom resource. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/webhooks.md)
- The Dynamo Operator's built-in certificate controller checks certificate validity and renews webhook certificates before they expire. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/webhooks.md)

## Extracted text segment 2

- The cluster-wide operator leaves validation to the namespace-restricted operator while its lease is active and takes over when the lease expires. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/webhooks.md)
- The source reports that webhook validation adds approximately 10 to 50 milliseconds to each resource operation. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/webhooks.md)
