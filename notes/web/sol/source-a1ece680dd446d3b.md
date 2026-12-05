---
type: document
title: "Multinode Deployments"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/multinode-deployments.md
description: Findings from the retrieved public document.
source_sha256: b532c4b1c889368eae5d33674cf179b465978c07cbb07a96416ee3c50ca2c1d4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo selects Grove by default when both Grove and LWS are installed. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/multinode-deployments.md)
- For vLLM deployments that use tensor or pipeline parallelism across nodes, Dynamo uses Ray to manage placement groups and spawn workers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/multinode-deployments.md)

## Extracted text segment 2

- The operator automatically sets the environment variables needed for vLLM compilation caching. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/multinode-deployments.md)
- The operator creates compilation cache mounts for SGLang and TensorRT-LLM, and those backends may require additional environment configuration. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/multinode/multinode-deployments.md)
