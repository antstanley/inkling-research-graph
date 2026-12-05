---
type: document
title: "Planner Design"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md
description: Findings from the retrieved public document.
source_sha256: 6ca3c5dc57d4be0cd89e8db9058c5b18556fd449b418e6dbd48435ff79f53bc1
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- When both scaling loops are enabled, Dynamo’s throughput-based loop sets the minimum replica count, and the faster load-based loop adjusts capacity at or above that minimum. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)
- Dynamo’s Planner reuses the latest valid Prometheus observations for KV hit rate and speculative decode acceptance length until newer valid values arrive. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)

## Extracted text segment 2

- When both scaling modes are enabled, throughput-based scaling sets the minimum replica count and load-based scaling adjusts capacity at shorter intervals. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)
- Retune periodically replays the most recent window of recorded traffic to evaluate a grid of router and Planner settings, then applies the best candidate. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)

## Extracted text segment 3

- Candidate replays use the same router seed and ordinal request IDs to compare configurations with common randomness within each window. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)
- The load predictor pre-sweep selects the candidate with the lowest weighted one-step forecast error at each throughput interval. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)

## Extracted text segment 4

- The Planner's runtime I/O loop collects observations and applies scaling changes. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)
- The Planner's throughput scaling algorithm uses predictions to guide scaling. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/planner/planner-design.md)
