---
type: document
title: "v1.6.1"
resource: https://docs.nvidia.com/dynamo/v1.6.1/llms.txt
description: Findings from the retrieved public document.
source_sha256: be9c621ab9fd6404100078fda21d3d6c2967897db4834dc79bb552e630b5e2fa
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- Dynamo can route a request to the worker most likely to have its prompt prefix in cache. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)
- Dynamo's disaggregated serving runs prefill and decode in separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)

## Extracted text segment 2

- Dynamo's KV-aware router selects workers based on reusable cache state and projected active load. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)
- Dynamo's disaggregated serving mode assigns prefill and decode to separate workers. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)

## Extracted text segment 3

- Dynamo Planner uses engine performance models and predicted traffic to scale prefill and decode replicas toward latency targets. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)
- Dynamo runs each stage of a multi-stage vLLM-Omni pipeline on a dedicated GPU so stages can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)

## Extracted text segment 4

- Dynamo reuses cached vision encoder embeddings when the same multimodal content appears again. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)
- Dynamo can scale vision encoding independently by assigning it to its own worker. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)

## Extracted text segment 5

- Dynamo’s Mocker engine can run workflows without a GPU backend. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)
- NIXL Connect is a Python library that uses RDMA to accelerate data transfers between workers in a Dynamo graph. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)

## Extracted text segment 6

- NVIDIA Dynamo Snapshot uses CUDA and host checkpointing to restore warm inference workers on Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)
- NVIDIA reports that Dynamo's Flash Indexer tracks every cached KV block across all inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/v1.6.1/llms.txt)
