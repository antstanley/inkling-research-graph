---
type: document
title: "Multinode Orchestration"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/multinode-orchestration.md
description: Findings from the retrieved public document.
source_sha256: fb9d88c57200f16d6b8980ecf9e2d24faf6c72e973795c79a84d1c7ab57d02c0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Gang scheduling places all required Pods together to prevent workloads from stalling after a partial resource allocation. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/multinode-orchestration.md)
- Starting in Dynamo 1.6.0, multinode components can use separate leader and worker Pod templates to customize images, resources, placement, or commands. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/multinode-orchestration.md)
