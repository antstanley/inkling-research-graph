---
type: document
title: "Multinode Deployments"
resource: https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/multinode/multinode-deployments.md
description: Findings from the retrieved public document.
source_sha256: 9be38d495396025c3901c37d9c86245ba82bb60ce33e442286ad65e4bf3de067
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo defaults to Grove when both Grove and LWS are installed. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/multinode/multinode-deployments.md)
- In a Dynamo multinode deployment, the total GPU count equals the number of physical nodes multiplied by the GPU count per node. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/multinode/multinode-deployments.md)

## Extracted text segment 2

- The operator automatically configures the environment variables needed for vLLM compilation caching when the component marks a volume mount as a compilation cache. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/multinode/multinode-deployments.md)
- The operator creates compilation cache volume mounts for other backends, including SGLang and TensorRT-LLM, which may require additional environment configuration. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/multinode/multinode-deployments.md)
