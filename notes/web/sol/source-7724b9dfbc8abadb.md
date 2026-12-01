---
type: document
title: "Topology Aware Scheduling"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/topology-aware-scheduling.md
description: Findings from the retrieved public document.
source_sha256: 8876a668ab97903b1d3b52214d9dbd154908593964f3780ce6c83d9ba2847eb9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses topology-aware scheduling to place related inference pods within the same network domain, such as a rack or block. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/topology-aware-scheduling.md)
- For multinode services, the scheduler packs each replica's nodes into one instance of the requested domain. Different replicas can occupy different instances. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/topology-aware-scheduling.md)
