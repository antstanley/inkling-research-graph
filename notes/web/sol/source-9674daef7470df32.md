---
type: document
title: "EFA (RDMA over AWS Fabric) on EKS"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/rdma-setup/efa-on-aws.md
description: Findings from the retrieved public document.
source_sha256: 57805198eba819a561c8420567905c458d28f1b6980e1ccee3ea4dd536c0cab0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo uses GPU-Direct RDMA over AWS EFA to transfer the KV cache directly between prefill and decode GPUs on different nodes. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/rdma-setup/efa-on-aws.md)
- The guide reports that Llama-3.1-8B with an input length of 8,000 tokens took about 98 seconds to produce the first token over TCP and about 1 second over EFA. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/rdma-setup/efa-on-aws.md)

## Extracted text segment 2

- The source reports that legacy EFA memory registration returns EFAULT for CUDA VRAM on GB200 systems running arm64 kernels with 64 KB pages. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/rdma-setup/efa-on-aws.md)
- The source says upstream libfabric v2.5.x fixes the registration bug through a rewrite, while EFA installer 1.48.0 ships an AWS build with the older code path. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/rdma-setup/efa-on-aws.md)
