---
type: document
title: "Amazon Elastic Kubernetes Service (EKS)"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/aws/eks-setup.md
description: Findings from the retrieved public document.
source_sha256: ff65642d880af5b49538764616700c65d0070968172494b63b4073bf6e2010e0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo deployment guide demonstrates how to run the platform on Amazon Elastic Kubernetes Service. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/aws/eks-setup.md)
- The disaggregated serving example keeps prefill and decode workers in the same availability zone so they can exchange KV-cache data over EFA. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/aws/eks-setup.md)

## Extracted text segment 2

- The source attributes the added latency on each worker’s first transfer to the NIXL backend handshake and initialization. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/aws/eks-setup.md)
- AWS Capacity Blocks for ML reserve GPU instances for a fixed window that can last hours to days. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/aws/eks-setup.md)
