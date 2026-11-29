---
type: document
title: "v1.4.1"
resource: https://docs.nvidia.com/dynamo/v1.4.1/llms.txt
description: Findings from the retrieved public document.
source_sha256: d85f61568e286ed5ec2126374bbd9fb4198a53d62bca317f2f073abc39120ec5
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo can split prefill and decode into separate worker pools in a Kubernetes deployment. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)
- Dynamo can recover an in-flight generation after a worker fails by retrying it on a healthy worker. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)

## Extracted text segment 2

- Dynamo's KV-aware router uses cache overlap to select a worker for each request. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)
- Dynamo caches vision encoder embeddings so it can reuse them when multimodal content repeats. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)

## Extracted text segment 3

- Dynamo’s request migration preserves token state and reissues in-flight requests on healthy workers after a worker fails. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)
- Dynamo’s Planner uses engine performance models and traffic prediction to scale prefill and decode replicas. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)

## Extracted text segment 4

- Dynamo runs SGLang prefill and decoding on separate workers that transfer KV cache data using RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)
- Dynamo's shadow engine failover keeps a standby engine attached to model weights in GPU memory, allowing recovery from a process failure without reloading the model. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)

## Extracted text segment 5

- DynoSim uses a discrete-event model driven by workloads to map serving trade-offs before validation on a real cluster. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)
- NVIDIA reports that Dynamo's Flash Indexer tracks cached KV blocks across inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/v1.4.1/llms.txt)
