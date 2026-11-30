---
type: document
title: "Operator TLS"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/operator-tls.md
description: Findings from the retrieved public document.
source_sha256: 61b6c689ba3294f2f68aca0c40de227576249e5d92b385d3678e107add08a79f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo operator can automatically apply platform-level TLS settings for internal TCP and NATS transports to every DynamoGraphDeployment pod it manages. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/operator-tls.md)
- Frontend HTTPS and mutual TLS are configured separately through environment variables in the frontend container's pod template. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/operator-tls.md)
