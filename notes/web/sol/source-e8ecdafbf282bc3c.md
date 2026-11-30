---
type: document
title: "Connect Claude Code to tools via MCP - Claude Code Docs"
resource: https://code.claude.com/docs/en/mcp
description: Findings from the retrieved public document.
source_sha256: 76268b25285fef1fe973d06d3242cee745e8b9bcc3ed81bcf93a6652caed9e13
reading_scope: Full extracted publisher body
reviewed_chunks: 12
---

## Extracted text segment 1

- Claude Code uses the open-source Model Context Protocol to access external tools, databases, and APIs through MCP servers. [Primary source](https://code.claude.com/docs/en/mcp)
- Remote MCP servers can use a persistent two-way WebSocket connection to push unsolicited events to Claude. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 2

- Claude Code can load a previously used remote MCP server’s tool list from its discovery cache and defer connecting until the first tool call. [Primary source](https://code.claude.com/docs/en/mcp)
- Claude Code redacts text that resembles credentials from MCP connection failure details. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 3

- In interactive terminal sessions, Claude Code refreshes an MCP server’s offerings when it receives a list_changed notification, without requiring a reconnect. [Primary source](https://code.claude.com/docs/en/mcp)
- The documentation says Claude Code makes up to three retries when an HTTP or SSE server’s initial connection fails with a transient error. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 4

- The documentation says eligible MCP tool calls in the main conversation move to the background after two minutes, allowing Claude to keep working. [Primary source](https://code.claude.com/docs/en/mcp)
- An MCP task running on a remote server continues after the user exits Claude Code. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 5

- Claude Code requests the status of an MCP task immediately after receiving the task response and continues polling at the configured interval. [Primary source](https://code.claude.com/docs/en/mcp)
- According to the documentation, Claude Code imposes no default time limit on background MCP tasks outside cloud sessions and claude.ai chats. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 6

- MCP server configuration scope determines which projects load the server and whether teammates share its configuration. [Primary source](https://code.claude.com/docs/en/mcp)
- When a server is defined in multiple places, Claude Code connects once and uses the complete definition from the highest-precedence source. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 7

- Claude Code supports OAuth 2.0 to authenticate connections to remote MCP servers. [Primary source](https://code.claude.com/docs/en/mcp)
- Claude Code lets users limit the OAuth scopes requested for an MCP server to an approved subset. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 8

- Claude Code reruns the MCP header helper on each connection, including at session start and on reconnect, once the applicable trust check passes. [Primary source](https://code.claude.com/docs/en/mcp)
- Claude Code can import MCP server configurations from Claude Desktop on macOS and Windows Subsystem for Linux. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 9

- According to the documentation, Claude Code retries the connector list fetch up to three times in the background after a temporary network failure at session startup. [Primary source](https://code.claude.com/docs/en/mcp)
- In local and SSH desktop sessions, the desktop app removes tools blocked by the organization before passing the connector to Claude Code. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 10

- Claude Code converts MCP tool schemas with root-level combinators into single objects and describes the parameter groupings in the tool description. [Primary source](https://code.claude.com/docs/en/mcp)
- MCP elicitation lets a server request structured input during a task. Claude Code can show a terminal dialog and relay the user’s response to the server. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 11

- Claude Code’s tool search saves context space by loading MCP tool definitions only when Claude needs them. [Primary source](https://code.claude.com/docs/en/mcp)
- For connectors covered by Anthropic’s security scanning, a skill version must pass the scan before Claude Code loads it. [Primary source](https://code.claude.com/docs/en/mcp)

## Extracted text segment 12

- Claude Code loads an MCP server’s tools into context when alwaysLoad is true, regardless of the global tool search setting. [Primary source](https://code.claude.com/docs/en/mcp)
- Claude Code exposes prompts from connected MCP servers as commands and inserts their results directly into the conversation. [Primary source](https://code.claude.com/docs/en/mcp)
