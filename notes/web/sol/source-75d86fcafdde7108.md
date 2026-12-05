---
type: document
title: "RDMA / InfiniBand on AKS"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/rdma-infini-band.md
description: Findings from the retrieved public document.
source_sha256: 3bbe13c2c8324f0d8595c8167067f650ff42e8834ecad5753d6fe26a9518a673
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- RDMA over InfiniBand lets GPUs on different AKS nodes transfer KV cache data directly between Dynamo prefill and decode workers, bypassing CPU and kernel overhead. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/rdma-infini-band.md)
- The guide reports a time to first token of about 98 seconds with TCP fallback and about 200 to 500 milliseconds with RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/rdma-infini-band.md)

## Extracted text segment 2

- Without nvidia_peermem, InfiniBand RDMA transfers stage data through host memory. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/rdma-infini-band.md)
- When the GPU Operator manages drivers with RDMA enabled, its driver DaemonSet builds and loads nvidia_peermem. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/rdma-infini-band.md)
