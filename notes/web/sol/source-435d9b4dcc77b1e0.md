---
type: document
title: "Azure Kubernetes Service (AKS)"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/aks-setup.md
description: Findings from the retrieved public document.
source_sha256: 9860d7a9d877fea37cb764c6fb432c8fe20037887ae5e6ceec2b8ab55a2c4c51
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- On Azure Kubernetes Service, the NVIDIA GPU Operator manages GPU drivers, the container toolkit, the device plugin, and monitoring on GPU nodes. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/aks-setup.md)
- For disaggregated inference, the guide reports a time to first token of about 98 seconds when KV cache transfers fall back to TCP, versus about 200–500 milliseconds with RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/cloud-provider-guides/azure/aks-setup.md)
