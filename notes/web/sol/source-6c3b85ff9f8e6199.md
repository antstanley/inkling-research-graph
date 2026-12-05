---
type: document
title: "Dynamo Benchmarking Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/dynamo-benchmarking.md
description: Findings from the retrieved public document.
source_sha256: 95443fa0643ebd6fed0d3686ce4f359a1c744e4762e000ce3f29d8d5530253d7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo runs client-side benchmarks on a local machine and runs server-side benchmarks inside Kubernetes using internal service URLs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/dynamo-benchmarking.md)
- Dynamo uses AIPerf to benchmark HTTP endpoints at multiple concurrency levels and records latency, throughput, and time to first token. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/dynamo-benchmarking.md)

## Extracted text segment 2

- Server-side benchmarks run inside the Kubernetes cluster and reach services through Kubernetes DNS. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/dynamo-benchmarking.md)
- Dynamo's mocker backend generates simulated inference responses so developers can test deployments without GPUs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/dynamo-benchmarking.md)
