---
type: document
title: "Planner"
resource: https://docs.nvidia.com/dynamo/v1.2.0/components/planner.md
description: Findings from the retrieved public document.
source_sha256: b2f504d75f2176dba607d75c8e2a9ccf1969a9c8fd5385d8b56eb847258b4144
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When both Dynamo Planner scaling modes are enabled, throughput-based scaling sets a minimum capacity and load-based scaling adjusts replica counts above it in real time. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner.md)
- Dynamo Planner can terminate a worker with active requests during scale-down, causing requests still in prefill on that worker to fail. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner.md)

## Extracted text segment 2

- The throughput planner forecasts traffic using request counts, input and output sequence lengths, and the KV cache hit rate when available. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner.md)
- In advisory mode, the local Planner computes recommended prefill and decode replica counts and includes them in diagnostics reports. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner.md)
