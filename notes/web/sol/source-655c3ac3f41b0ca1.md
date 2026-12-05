---
type: document
title: "Storage for Model Caching on AKS"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/aks-storage.md
description: Findings from the retrieved public document.
source_sha256: c180c65126acb1ae1596c933f6d97ae9d90cdfde5b26417637ac3a4bade12b4d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo guide calls for persistent model caches on AKS to avoid repeated downloads and reduce cold-start latency. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/aks-storage.md)
- The Dynamo guide recommends node-local CSI storage for compilation caches and lists Azure Disk as a persistent option when the GPU configuration is fixed. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/aks-storage.md)
