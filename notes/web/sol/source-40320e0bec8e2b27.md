---
type: document
title: "Topology Aware Scheduling"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/topology-aware-scheduling.md
description: Findings from the retrieved public document.
source_sha256: 486f95b4c766b11bc173075ee09329ef64599ade0a6c274c550da1893df7bc7b
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Topology Aware Scheduling can place related inference pods within a shared network domain, such as a rack or block. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/topology-aware-scheduling.md)
- For multinode services, Dynamo applies topology constraints per replica, so each replica’s nodes share a domain instance and different replicas can occupy different instances. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/topology-aware-scheduling.md)

## Extracted text segment 2

- In ClusterTopology, levels listed earlier in spec.levels are broader than levels listed later. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/topology-aware-scheduling.md)
- A service-level constraint must be as narrow as or narrower than the deployment-level constraint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/topology-aware-scheduling.md)
