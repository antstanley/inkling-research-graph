---
type: document
title: "SLA-Driven Profiling with DynamoGraphDeploymentRequest"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/components/planner/sla-driven-profiling.md
description: Findings from the retrieved public document.
source_sha256: f14d2d8e43b3d05e17568d59be899d9fdba753817f8024408867fba62565a19d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo lets users declare performance requirements in a DynamoGraphDeploymentRequest, and the Dynamo Operator handles profiling and deployment. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/planner/sla-driven-profiling.md)
- The profiler recommends prefill and decode parallelization mappings that maximize throughput per GPU while meeting time-to-first-token and inter-token latency targets. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/planner/sla-driven-profiling.md)

## Extracted text segment 2

- The profiler records time to first token and per-GPU throughput at each tested input sequence length for the recommended prefill engine. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/planner/sla-driven-profiling.md)
- The profiler records inter-token latency and per-GPU throughput for the recommended decode engine at each tested combination of KV cache usage and average context length. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/planner/sla-driven-profiling.md)
