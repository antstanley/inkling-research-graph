---
type: document
title: "DynoSim Replay CLI Reference"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/dyno-sim-replay-cli-reference.md
description: Findings from the retrieved public document.
source_sha256: b4b28088df8310896cee47f09ce711bffccad29dce13b2d69bf5f3545c2f5b16
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- AISimulate's Dynamo prediction command simulates one specific workload and deployment configuration per run. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/dyno-sim-replay-cli-reference.md)
- AISimulate's Weka importer preserves zero output tokens and replays those requests as prefill-only work. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/dyno-sim-replay-cli-reference.md)

## Extracted text segment 2

- The Weka compatibility adapter in Dynamo delegates agentic graph construction to aisim-core. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/dyno-sim-replay-cli-reference.md)
- Agentic replay assigns trajectories to fixed lanes, and each lane waits for its current trajectory to finish before starting the next. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/dyno-sim-replay-cli-reference.md)

## Extracted text segment 3

- During AgentX trace replay, conversation affinity binds prefill and decode worker pools independently. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/dyno-sim-replay-cli-reference.md)
- The prediction JSON preserves the Dynamo runner report with summary metrics and any available Planner diagnostics. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/dyno-sim-replay-cli-reference.md)
