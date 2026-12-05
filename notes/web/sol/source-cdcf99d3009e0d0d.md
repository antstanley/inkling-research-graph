---
type: document
title: "Amazon EFS Setup for EKS"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/model-storage/efs.md
description: Findings from the retrieved public document.
source_sha256: 622e5bba7dd7ea8bfd06e0f40e9308372c58951bf70b4856939f14b513debb8a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses Amazon EFS to share model weights and compilation cache across nodes in an EKS cluster. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/model-storage/efs.md)
- The guide creates three Kubernetes persistent volume claims because Dynamo recipe examples reference each claim individually. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/model-storage/efs.md)
