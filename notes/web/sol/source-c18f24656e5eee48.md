---
type: document
title: "MCP Relay - OpenClaw"
resource: https://docs.openclaw.ai/plugins/mcp-relay
description: Findings from the retrieved public document.
source_sha256: 92f872c590f56a51872c9f286e522091ad953ec897378d84d2d58e61f2a60ae6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw tunnels HTTP and WebSocket traffic for the embedded Control UI over the Gateway’s outbound relay connection. [Primary source](https://docs.openclaw.ai/plugins/mcp-relay)
- The Gateway checks the grant’s current authority on every operation and caps access at the intersection of the grant’s scope ceiling and the principal’s current permissions. [Primary source](https://docs.openclaw.ai/plugins/mcp-relay)
