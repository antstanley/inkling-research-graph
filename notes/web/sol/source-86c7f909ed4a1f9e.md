---
type: document
title: "Secure MCP Tunnel | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/secure-mcp-tunnels
description: Findings from the retrieved public document.
source_sha256: 94fcce0fe80bbfbc7886bbacf793940e21db5c3a908e54ead6c2367b626caa64
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Secure MCP Tunnel gives supported OpenAI products access to private MCP servers through an outbound-only connection. [Primary source](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)
- The tunnel client waits for queued MCP requests, forwards them to the private server, and sends the responses back through the tunnel. [Primary source](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)

## Extracted text segment 2

- The documentation states that tunnel permissions are assigned at the organization level. [Primary source](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)
- The documentation explains that OAuth discovery can pass through the tunnel, allowing the MCP server to remain private. [Primary source](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)
