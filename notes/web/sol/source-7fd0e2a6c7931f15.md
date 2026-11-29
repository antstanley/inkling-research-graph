---
type: document
title: "Agent - OpenClaw"
resource: https://docs.openclaw.ai/cli/agent
description: Findings from the retrieved public document.
source_sha256: 3128fd6f3eaa49670124e8ebb19c7e63d903af1df9350d2786ee548f23f62323
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The OpenClaw agent exec command runs a single agent turn locally without connecting to a Gateway. [Primary source](https://docs.openclaw.ai/cli/agent)
- When agent exec uses a retained state directory, it requires exclusive access and holds the lock throughout the run. [Primary source](https://docs.openclaw.ai/cli/agent)

## Extracted text segment 2

- The evaluation harness defaults to 18 cells per model, covering two tasks and three modes with three repetitions each. [Primary source](https://docs.openclaw.ai/cli/agent)
- The opt-in performance workloads compare Code Mode with normal OpenClaw tool exposure while holding the prompt, seeded inputs, allowed tools, model, and thinking setting constant. [Primary source](https://docs.openclaw.ai/cli/agent)

## Extracted text segment 3

- The evaluation matrix records hashes for source and artifacts and refuses comparisons when paired cells or their workload fingerprints differ. [Primary source](https://docs.openclaw.ai/cli/agent)
- The harness reports startup, task, and interview durations separately for each Gateway. [Primary source](https://docs.openclaw.ai/cli/agent)

## Extracted text segment 4

- The CLI exposes a top-level deliveryStatus field in JSON output so scripts can distinguish successful, suppressed, partially failed, and failed deliveries. [Primary source](https://docs.openclaw.ai/cli/agent)
- A partial delivery failure means at least one payload was sent before a later payload failed. [Primary source](https://docs.openclaw.ai/cli/agent)
