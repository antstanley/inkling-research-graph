---
type: document
title: "Environment variables - OpenClaw"
resource: https://docs.openclaw.ai/help/environment
description: Findings from the retrieved public document.
source_sha256: f1e7d5eb9a114e4634c01dade5a371c12612a1f1ea21cf44b75f99aa67ded081
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- OpenClaw gives operator-owned systemd service variables precedence over values in the global .env file. [Primary source](https://docs.openclaw.ai/help/environment)
- OpenClaw keeps the Gateway main thread uncached because Node's synchronous cache flush can stall its event loop during startup or shutdown. [Primary source](https://docs.openclaw.ai/help/environment)

## Extracted text segment 2

- OpenClaw uses nonrecursive directory notifications for config hot reload and performs guarded reconciliation every five minutes to catch missed events, according to the source. [Primary source](https://docs.openclaw.ai/help/environment)
- OpenClaw blocks provider credential and endpoint redirect settings from workspace .env files while allowing ordinary project variables. [Primary source](https://docs.openclaw.ai/help/environment)
