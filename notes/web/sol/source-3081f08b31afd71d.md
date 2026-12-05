---
type: document
title: "Multinode Deployments"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/multinode-deployments.md
description: Findings from the retrieved public document.
source_sha256: 0059bdb43853825554be83be768e6f255845cebefcd505587d61d3b411ede251
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When both Grove and LWS are available, Dynamo selects Grove by default. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/multinode-deployments.md)
- The Dynamo operator uses Ray to run vLLM workloads that span multiple nodes with tensor or pipeline parallelism. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/multinode-deployments.md)

## Extracted text segment 2

- The operator automatically configures the environment variables needed for a vLLM compilation cache volume. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/multinode-deployments.md)
- The operator creates compilation cache volume mounts for other backends, which may require additional environment configuration. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/multinode/multinode-deployments.md)
