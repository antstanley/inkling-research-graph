---
type: document
title: "Planner"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/planner.md
description: Findings from the retrieved public document.
source_sha256: ec597d162ca0ead905c0c80d35b6a77e519c06f1e6f1d43813910c0ee177132a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Planner’s load-based scaling fits a linear regression to live ForwardPassMetrics to adjust replica counts. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/planner.md)
- When both scaling modes are enabled, throughput-based scaling sets the minimum capacity and load-based scaling adjusts capacity above that floor. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/planner.md)

## Extracted text segment 2

- The autoscaler uses ForwardPassMetrics from Dynamo’s event plane to track iteration wall time, scheduled prefill and decode tokens, and queued requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/planner.md)
- Planner diagnostics aggregate snapshots from each tick and use the tick timestamp so reports work with both live wall-clock time and simulated replay time. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/planner.md)
