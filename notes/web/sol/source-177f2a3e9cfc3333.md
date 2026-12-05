---
type: document
title: "Secure Deployment Guidelines"
resource: https://docs.nvidia.com/dynamo/dev/security/secure-deployment-guidelines.md
description: Findings from the retrieved public document.
source_sha256: 48fb6a8ab3a38142cab2ee45a8c763a252aa3b335750e5f013580eba18df37ea
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide describes a trust model in which external clients access Dynamo’s inference frontend through an authenticating gateway and internal communications stay on an isolated network. [Primary source](https://docs.nvidia.com/dynamo/dev/security/secure-deployment-guidelines.md)
- Dynamo’s event plane carries KV-cache events for routing, and the guide recommends restricting who can publish or subscribe because those events can reveal information about prompts. [Primary source](https://docs.nvidia.com/dynamo/dev/security/secure-deployment-guidelines.md)

## Extracted text segment 2

- Dynamo’s internal control and diagnostic interfaces are intended for use within a trusted network. [Primary source](https://docs.nvidia.com/dynamo/dev/security/secure-deployment-guidelines.md)
- The Dynamo Operator ships without a default Kubernetes NetworkPolicy. [Primary source](https://docs.nvidia.com/dynamo/dev/security/secure-deployment-guidelines.md)
