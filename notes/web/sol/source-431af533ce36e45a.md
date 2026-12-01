---
type: document
title: "Planner Design"
resource: https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/planner-design.md
description: Findings from the retrieved public document.
source_sha256: 9cfdb3c3445e4eb7a1b889338a86a8842c0aac755d0247d359a3562ee598e363
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s Planner supports throughput-based autoscaling that combines profiling data with traffic forecasts. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/planner-design.md)
- When both modes are enabled, throughput-based scaling sets a minimum replica count and load-based scaling adjusts replicas above that minimum. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/planner-design.md)

## Extracted text segment 2

- The load-based scaling logic uses linear regression over a sliding window. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/planner-design.md)
- The performance interpolation module loads NPZ data and interpolates throughput and latency. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/component-design/planner-design.md)
