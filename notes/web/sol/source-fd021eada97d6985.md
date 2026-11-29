---
type: document
title: "Configuration — gateway - OpenClaw"
resource: https://docs.openclaw.ai/gateway/config-gateway
description: Findings from the retrieved public document.
source_sha256: 94e673c6af117b2879c8e6241241d87ed81607fe42019425b2b27a5572e0b8f9
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Gateway uses one local listening port for both WebSocket and HTTP traffic. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- The Gateway requires authentication when it binds to a non-loopback address. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- Named operator roles govern access to other users’ sessions, which agents users can run, and the maximum scopes they can receive. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)

## Extracted text segment 2

- The Gateway denies access for plugin-dependent staff roles when the plugin is unavailable, fails to load, or provides no current authorization. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- The Gateway can rate-limit failed authentication by client IP and auth scope, tracking shared-secret and device-token attempts separately. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- The Gateway limits Control UI favicon and link-preview requests to public destinations and rechecks favicon redirects under its SSRF policy. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)

## Extracted text segment 3

- OpenClaw starts the operator terminal as a host PTY in the selected agent workspace. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- OpenClaw requires encrypted WebSocket connections for direct Gateway access to public hosts. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- The Gateway enforces disabled uploads server-side, including requests from stale browser sessions and direct API clients. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)

## Extracted text segment 4

- With automatic reload enabled, OpenClaw validates replacement TLS material before renewing all Gateway HTTPS listeners and preserves existing connections. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- The source says OpenClaw’s default automatic resource profile selects lean below 8 GiB of effective memory and standard at 8 GiB or more. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
- In lean mode, the Gateway starts workers above a pool’s minimum only when measured memory use, pending reservations, and the estimated worker cost fit within the budget. Otherwise, the task waits in the pool queue. [Primary source](https://docs.openclaw.ai/gateway/config-gateway)
