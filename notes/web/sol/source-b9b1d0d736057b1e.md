---
type: document
title: "Command queue - OpenClaw"
resource: https://docs.openclaw.ai/concepts/queue
description: Findings from the retrieved public document.
source_sha256: 81c3317c7ec3a4f3b271406f419c910b3acdaad11c46b9cdd1c6ee60e239f70e
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenClaw uses an in-process queue to serialize inbound auto-reply runs within each session while allowing runs in different sessions to proceed in parallel. [Primary source](https://docs.openclaw.ai/concepts/queue)
- OpenClaw measures Gateway followup and collect debounce windows using elapsed time, so wall-clock adjustments leave the wait duration unchanged. [Primary source](https://docs.openclaw.ai/concepts/queue)

## Extracted text segment 2

- OpenClaw processes a plain-text answer to a pending agent question before applying its normal queue rules. [Primary source](https://docs.openclaw.ai/concepts/queue)
- In collect mode, OpenClaw appends the combined turn and marks its source inputs as consumed in a single transaction. [Primary source](https://docs.openclaw.ai/concepts/queue)

## Extracted text segment 3

- The watchdog tracks native execution progress and wait deadlines independently of diagnostic logging. [Primary source](https://docs.openclaw.ai/concepts/queue)
- OpenClaw attempts one continuation when recovery aborts an interactive turn before it replies and the request is already saved in the transcript. [Primary source](https://docs.openclaw.ai/concepts/queue)
