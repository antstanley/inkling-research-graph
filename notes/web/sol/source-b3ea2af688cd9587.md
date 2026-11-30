---
type: document
title: "Dynamo Benchmarking | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/benchmarks/benchmarking
description: Findings from the retrieved public document.
source_sha256: 54db0917c146d50d5a61ccc4dcaaca9fff5e6cd083ad8fb6a2afe4dda3b51c1e
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- AIPerf measures inference throughput, request latency, time to first token, and inter-token latency. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/benchmarks/benchmarking)
- Server-side benchmarks run inside the Kubernetes cluster and reach deployments through internal service URLs. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/benchmarks/benchmarking)

## Extracted text segment 2

- Dynamo runs server-side benchmarks inside the Kubernetes cluster to avoid port-forwarding overhead and support high-load testing. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/benchmarks/benchmarking)
- Dynamo provides DynoSim and the mocker backend to simulate LLM inference for development and testing without GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/benchmarks/benchmarking)
