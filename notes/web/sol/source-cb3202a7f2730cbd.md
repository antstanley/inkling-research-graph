---
type: document
title: "SLA-Driven Profiling with DynamoGraphDeploymentRequest"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-driven-profiling.md
description: Findings from the retrieved public document.
source_sha256: b627a03c6349680fef9f15f06b8b953e95fc45277fdb332bb6fece8512f5c4d4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo Operator uses performance requirements declared in a DynamoGraphDeploymentRequest to automate profiling and deployment. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-driven-profiling.md)
- The profiler selects prefill and decode parallelization mappings that maximize throughput per GPU while meeting latency targets for time to first token and inter-token latency. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-driven-profiling.md)

## Extracted text segment 2

- The DGDR controller forwards the profiling configuration to the profiler script. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-driven-profiling.md)
- The decode profiler records inter-token latency and per-GPU throughput for each tested combination of KV cache usage and average context length. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-driven-profiling.md)
