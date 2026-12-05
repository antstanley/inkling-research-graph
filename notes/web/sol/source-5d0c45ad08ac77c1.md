---
type: document
title: "Planner Configuration (PlannerConfig)"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md
description: Findings from the retrieved public document.
source_sha256: 53f6ef99c94c74f67d7dcfa52c1557c61c6f832f9ed83d4f661205f92580c742
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- The Dynamo Planner accepts a YAML or JSON file path or an inline JSON string and validates the configuration at startup. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)
- The Planner's throughput and latency optimization modes use fixed thresholds for queue depth and KV cache utilization. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)

## Extracted text segment 2

- Planner applies queue scaling, prefix-cache discounts, and next-request estimates before querying AISimulate for a forward-pass prediction. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)
- Planner caps the replica-count change for each component in response to a single throughput observation. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)

## Extracted text segment 3

- The Planner keeps serving with its active configuration while it prepares a proposed update. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)
- During each scheduling interval, the Planner checks which plugins are due to run according to their individual execution intervals. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)

## Extracted text segment 4

- Dynamo's local retune executor evaluates candidates only during offline Planner replay. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)
- Retune places a wall-clock deadline on each sweep. If the deadline expires, it terminates the sweep workers and records a timeout. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)

## Extracted text segment 5

- Retune replays each candidate until all requests in the window finish. Goodput scores use the original window length, while throughput scores use the full replay duration, including drain time. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)
- Retune evaluates load predictors before the main grid sweep and selects one predictor per throughput interval. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)

## Extracted text segment 6

- The profiler writes AICInterpolationSpec to the Planner ConfigMap so the Planner can reproduce a rapid-mode AIC sweep. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)
- When both scaling modes are enabled, the Planner requires a shorter adjustment interval for load scaling than for throughput scaling. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/planner-configuration.md)
