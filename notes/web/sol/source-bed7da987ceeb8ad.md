---
type: document
title: "Dynamo Benchmarking Guide"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/dynamo-benchmarking-guide.md
description: Findings from the retrieved public document.
source_sha256: 4a867b634de8584bba9ff3426f13fd7a6e1f3ee7c8ab405b61fbb464bb12c684
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo runs client-side benchmarks locally through Kubernetes port-forwarding and server-side benchmarks inside the cluster using internal service URLs. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/dynamo-benchmarking-guide.md)
- Dynamo’s benchmark runner uses AIPerf to measure latency, throughput, and time to first token across multiple concurrency levels. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/dynamo-benchmarking-guide.md)

## Extracted text segment 2

- Server-side benchmark jobs run inside Kubernetes and use service DNS to reach the services they benchmark. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/dynamo-benchmarking-guide.md)
- Dynamo’s mocker backend simulates LLM inference for development and testing without requiring GPUs. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/dynamo-benchmarking-guide.md)
