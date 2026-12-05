---
type: document
title: "Tailscale - OpenClaw"
resource: https://docs.openclaw.ai/gateway/tailscale
description: Findings from the retrieved public document.
source_sha256: eca3a4bb14735befa8c0645e2c0b78796354d2b56c4ebded8e4ce38efc6661d0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- OpenClaw can keep the Gateway bound to loopback while Tailscale provides HTTPS access to its dashboard and WebSocket endpoint through private Serve or public Funnel. [Primary source](https://docs.openclaw.ai/gateway/tailscale)
- OpenClaw gives portals separate private Tailscale Serve HTTPS ports, so public Funnel exposure of the Gateway leaves those portals private. [Primary source](https://docs.openclaw.ai/gateway/tailscale)

## Extracted text segment 2

- OpenClaw routes managed Serve and Funnel traffic through a dedicated loopback listener, while ordinary local clients use the configured Gateway port. [Primary source](https://docs.openclaw.ai/gateway/tailscale)
- The Gateway supports remote browser control by forwarding browser actions to a node on the browser machine. [Primary source](https://docs.openclaw.ai/gateway/tailscale)
