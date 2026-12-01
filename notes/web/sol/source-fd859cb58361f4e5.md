---
type: document
title: "Model Deployment Guide"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/model-deployment-guide.md
description: Findings from the retrieved public document.
source_sha256: fb6e07bc1dae43d079c93934f41242eedcb4668383fb399f17d6747fbab115ce
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s deployment operator detects the GPU model, memory capacity, and GPU count per node using DCGM or Kubernetes node labels. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/model-deployment-guide.md)
- Dynamo’s Planner scales prefill and decode replicas at runtime in disaggregated deployments to meet service-level targets as traffic changes. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/model-deployment-guide.md)

## Extracted text segment 2

- The source describes vLLM using Ray for multinode inference, with the Ray head on the leader node and agents on worker nodes. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/model-deployment-guide.md)
- The source says a DGD continues serving traffic after its originating DGDR is deleted. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/model-deployment-guide.md)
