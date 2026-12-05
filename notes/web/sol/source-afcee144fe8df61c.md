---
type: document
title: "Host OpenClaw sessions on a node - OpenClaw"
resource: https://docs.openclaw.ai/nodes/session-hosting
description: Findings from the retrieved public document.
source_sha256: 36fd5192b494bf5def6f776cbd719013333165eec5de6be9f5bf81b0d0ac066a
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Gateway applies plugin policies to node-hosted turns before saving the input or starting the worker. [Primary source](https://docs.openclaw.ai/nodes/session-hosting)
- The worker artifact bundles all its JavaScript dependencies, so the node can use it without installing packages or running lifecycle scripts. [Primary source](https://docs.openclaw.ai/nodes/session-hosting)

## Extracted text segment 2

- The source says OpenClaw can retain a worker for up to two minutes after turn cleanup completes so a follow-up can reuse the loaded runtime. [Primary source](https://docs.openclaw.ai/nodes/session-hosting)
- When a paired session host disconnects, its active placement stays active and appears offline until that host reconnects. [Primary source](https://docs.openclaw.ai/nodes/session-hosting)

## Extracted text segment 3

- OpenClaw uses the selected device folder in place and preserves it when the session is deleted. [Primary source](https://docs.openclaw.ai/nodes/session-hosting)
- OpenClaw rejects a filesystem-isolated worker launch if the node lacks isolation support or setup fails. [Primary source](https://docs.openclaw.ai/nodes/session-hosting)
