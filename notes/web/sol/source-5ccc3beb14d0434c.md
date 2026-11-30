---
type: document
title: "Multinode Deployment Guide"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/multinode/multinode-deployments.md
description: Findings from the retrieved public document.
source_sha256: 1dae06711cec370c60f1a04630b0c25b45033011fb4bab8571f511091bf64b79
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo defaults to Grove when both Grove and LWS are available. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/multinode/multinode-deployments.md)
- Dynamo uses Ray to distribute vLLM tensor- or pipeline-parallel workloads across nodes. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/multinode/multinode-deployments.md)

## Extracted text segment 2

- For vLLM, the operator automatically sets the environment variables needed for the compilation cache. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/multinode/multinode-deployments.md)
- The multinode deployment examples show how to configure GPU limits and tensor parallelism size. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/kubernetes-deployment/multinode/multinode-deployments.md)
