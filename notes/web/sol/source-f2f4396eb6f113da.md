---
type: document
title: "Dynamo Profiler"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dynamo-profiler.md
description: Findings from the retrieved public document.
source_sha256: d62b891462a9d25fc25d56b262629b55e8715b0cf410c14678b39bec44c179c7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In the default rapid mode, the Dynamo Profiler uses AIC simulation to score candidate configurations without consuming GPUs during profiling. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dynamo-profiler.md)
- In thorough mode, the Dynamo Profiler deploys each candidate as a Kubernetes workload and benchmarks it with AIPerf. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dynamo-profiler.md)

## Extracted text segment 2

- The profiler uses mock workers to replay modeled engine performance, allowing configuration and Planner tests to run without GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dynamo-profiler.md)
- When Mocker runs with the Planner, pre-deployment sweeping must be enabled to provide the simulated performance data Mocker needs. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dynamo-profiler.md)
