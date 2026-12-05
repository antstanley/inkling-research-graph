---
type: document
title: "Signal - OpenClaw"
resource: https://docs.openclaw.ai/channels/signal
description: Findings from the retrieved public document.
source_sha256: 615e3f6d578746855c024cf6e9463f65df4a8fac702480c2c6967324346e0601
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenClaw's downloadable Signal plugin connects the gateway to signal-cli over HTTP in both native daemon and container modes. [Primary source](https://docs.openclaw.ai/channels/signal)
- On POSIX systems, OpenClaw can use a private UNIX socket for a managed Signal daemon and requires an owner-only socket directory. [Primary source](https://docs.openclaw.ai/channels/signal)

## Extracted text segment 2

- OpenClaw uses pairing by default for Signal direct messages and ignores messages from unknown senders until they are approved. [Primary source](https://docs.openclaw.ai/channels/signal)
- OpenClaw’s Signal gateway receives events through server-sent events in native mode and through WebSocket in container mode. [Primary source](https://docs.openclaw.ai/channels/signal)

## Extracted text segment 3

- OpenClaw supports per-group Signal settings keyed by the group ID. [Primary source](https://docs.openclaw.ai/channels/signal)
- OpenClaw detects native Signal mentions from structured metadata when the bot account identity is configured. [Primary source](https://docs.openclaw.ai/channels/signal)
