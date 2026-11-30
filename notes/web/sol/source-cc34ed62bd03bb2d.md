---
type: document
title: "Deploy with DGD"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md
description: Findings from the retrieved public document.
source_sha256: 59cf0594233e29e62420cf0b515b20a776971d1945ee850b1eeb711fb69fe134
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A DynamoGraphDeployment defines one Kubernetes inference graph with a frontend and one or more workers. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)
- Disaggregated Dynamo serving uses separate worker pools for prompt processing and token generation and transfers the KV cache between them over the network. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)

## Extracted text segment 2

- Disaggregated serving transfers the KV cache between workers over the network. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)
- Pipeline parallelism divides a model into sequential stages made up of contiguous layers and passes activations only at stage boundaries. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)

## Extracted text segment 3

- The operator orders environment variables by their dependencies across layers, allowing a deployment-level variable to reference a component-specific override. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)
- For resources with an origin version of 1.8.0 or later, changing only the order of environment variables counts as a workload change and propagates to the selected provider. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)

## Extracted text segment 4

- Dynamo’s KV-aware routing sends requests to workers that already cache the prompt prefix to reduce time to first token. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)
- Dynamo can scale prefill and decode workers independently and transfer their KV cache data over RDMA. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-with-dgd.md)
