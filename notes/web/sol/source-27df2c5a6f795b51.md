---
type: document
title: "examples/backends/sglang/deploy/agg.yaml"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/autoscaling.md
description: Findings from the retrieved public document.
source_sha256: 111dae6c8ae76c3e71005e023fa23a1a39799af6bd7d321bedb4fdd21b441d0a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide uses the sglang-agg example to explain autoscaling for DynamoGraphDeployment services. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/autoscaling.md)
- Dynamo Planner uses inference metrics such as time to first token, inter-token latency, and KV cache utilization to make scaling decisions. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/autoscaling.md)

## Extracted text segment 2

- KEDA creates and manages a Kubernetes Horizontal Pod Autoscaler for a ScaledObject. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/autoscaling.md)
- A disaggregated Dynamo deployment can use separate autoscaling strategies for its prefill and decode services. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/autoscaling.md)
