---
type: document
title: "AKS Spot VMs"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/managed-kubernetes/azure/spot-vms.md
description: Findings from the retrieved public document.
source_sha256: 5ad58ce6198944e784b5d67b7c334d30484ff44075ad5bf3c896505d6ac56aa7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- AKS automatically taints every node in a Spot VM node pool. Pods need a matching toleration to schedule there. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/managed-kubernetes/azure/spot-vms.md)
- The Dynamo platform Helm chart includes a Spot VM values file that adds the required toleration to all Dynamo components. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/managed-kubernetes/azure/spot-vms.md)
