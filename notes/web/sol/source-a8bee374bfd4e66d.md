---
type: document
title: "Planner Guide | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-guide
description: Findings from the retrieved public document.
source_sha256: b1b19c00ffb25c287745cf2e5e3bc674bbff9da78b37fb1d542a73d5dc901e4a
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dynamo Planner adjusts the number of prefill and decode engine replicas at runtime to meet latency service-level targets. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-guide)
- Dynamo Planner uses live forward-pass metrics to tune its performance model and can build a regression model when a native AISimulate estimate is unavailable. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-guide)

## Extracted text segment 2

- The Planner reuses the latest valid KV hit rate and speculative decode acceptance length until it receives a newer valid value for each signal. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-guide)
- The Planner evaluates each retuning candidate by replaying the most recent request-trace window once, starting from the replica counts at the beginning of that window. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-guide)

## Extracted text segment 3

- With planning enabled, the profiler stores the planner configuration and engine performance data in separate Kubernetes ConfigMaps. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-guide)
- A hierarchical deployment exposes one public endpoint for a model and uses multiple private DGDs optimized for different request classes. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-guide)
