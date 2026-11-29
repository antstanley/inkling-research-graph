---
type: document
title: "dev"
resource: https://docs.nvidia.com/dynamo/dev/llms.txt
description: Findings from the retrieved public document.
source_sha256: cd798c5e0142eb234522b4234cbc92c91d48d52bb69560ff946d02782a384e86
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- Dynamo supports disaggregated serving on Kubernetes by assigning prefill and decode to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)
- Dynamo request migration retries in-flight generations on a healthy worker after a worker failure or shutdown interruption. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)

## Extracted text segment 2

- Dynamo’s KV-aware router uses cache overlap to select a worker for each request. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)
- The Dynamo frontend exposes an OpenAI-compatible HTTP API and a KServe gRPC API. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)

## Extracted text segment 3

- Dynamo Planner uses engine performance models and traffic forecasts to scale prefill and decode replicas toward TTFT and ITL service-level targets. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)
- SGLang separates prefill and decode workers in Dynamo and coordinates them through a bootstrap handshake with RDMA-based KV cache transfer. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)

## Extracted text segment 4

- Dynamo's load balancing for reinforcement learning rollouts considers cache reuse, current worker load, and queue pressure. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)
- Dynamo can scale vision encoders independently of language model workers. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)

## Extracted text segment 5

- Dynamo can serve MiniMax M3 NVFP4 with vLLM on GB200 in an aggregated setup or with separate prefill and decode stages. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)
- Dynamo provides a mock engine that runs its workflows without a physical GPU backend. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)

## Extracted text segment 6

- DynoSim uses workload-driven discrete-event simulation to map the NVIDIA Dynamo serving stack's Pareto frontiers before validation on a real cluster. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)
- NVIDIA reports that Dynamo's Flash Indexer tracks every cached KV block across inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/dev/llms.txt)
