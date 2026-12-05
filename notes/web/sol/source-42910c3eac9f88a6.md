---
type: document
title: "Dynamo v1.1.0"
resource: https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md
description: Findings from the retrieved public document.
source_sha256: f7fc1e951a5ada812512378ba562869ca724444174989cda702259a63d7af3c5
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo v1.1.0 lets the standalone KV indexer recover from node failures. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)
- Dynamo v1.1.0 adds a cache that allows SGLang to reuse embeddings across requests. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)

## Extracted text segment 2

- The Dynamo Kubernetes operator applies custom resource definitions from an init container so they reconcile on each operator restart. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)
- The Inference Gateway supports data-parallel routing to backend shards behind the gateway. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)

## Extracted text segment 3

- The Dynamo release notes report that the new linear-scan path reaches 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)
- Dynamo supports offline replay of captured traffic in aggregated and disaggregated configurations, including multi-worker replay of Mooncake-style traces. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)

## Extracted text segment 4

- Dynamo added a vLLM recipe for aggregated Qwen3-VL-30B serving with encoder caching. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)
- Dynamo now propagates child process exit codes so pod restarts report the actual failure code. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)

## Extracted text segment 5

- Dynamo v1.1.1 upgraded TensorRT-LLM from 1.3.0rc11 to 1.3.0rc13 to fix a scheduler deadlock that could hang the engine when KV cache reuse and chunked prefill were both enabled. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)
- The Dynamo release notes report that the project merged 896 pull requests from 113 contributors between v1.0.2 and v1.1.0. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-1-0.md)
