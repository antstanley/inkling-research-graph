---
type: document
title: "Dynamo Benchmarking Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/dynamo-benchmarking.md
description: Findings from the retrieved public document.
source_sha256: 81e5445ff4abbe8628b7a29ed942f48156e9394c9fe4e1beacb059689ff40dc1
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo runs server-side benchmarks inside the Kubernetes cluster and reaches deployments through internal service URLs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/dynamo-benchmarking.md)
- Dynamo's benchmarking framework tests HTTP endpoints at configurable concurrency levels. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/dynamo-benchmarking.md)

## Extracted text segment 2

- Dynamo runs server-side benchmarks inside the Kubernetes cluster and reaches target services through Kubernetes service DNS. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/dynamo-benchmarking.md)
- Dynamo’s mocker backend simulates LLM inference for development and testing without using GPUs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/dynamo-benchmarking.md)
