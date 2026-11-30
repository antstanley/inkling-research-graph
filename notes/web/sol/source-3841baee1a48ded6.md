---
type: document
title: "Authentication – Plugins | OpenAI Developers"
resource: https://developers.openai.com/plugins/build/auth
description: Findings from the retrieved public document.
source_sha256: 8e7c24a38be146ebc84bf47da11dacac6319f278ba289d29dee1cbd688ab9598
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The guide states that the same MCP authorization contract applies to plugins in ChatGPT and Codex. [Primary source](https://developers.openai.com/plugins/build/auth)
- The MCP resource server checks the access token on every request before running a tool, including its issuer, audience, expiration, and scopes. [Primary source](https://developers.openai.com/plugins/build/auth)

## Extracted text segment 2

- With Client ID Metadata Documents, ChatGPT uses the HTTPS URL of its metadata document as its stable OAuth client identifier. [Primary source](https://developers.openai.com/plugins/build/auth)
- An MCP server can use mutual TLS to verify ChatGPT’s client identity at the transport layer. [Primary source](https://developers.openai.com/plugins/build/auth)

## Extracted text segment 3

- The profile metadata marker identifies which tool supplies profile information to OpenAI. [Primary source](https://developers.openai.com/plugins/build/auth)
- The fictional Moonwaffle example assigns each connected profile its own opaque ID and keeps it stable across reconnections, token refreshes, and display name changes. [Primary source](https://developers.openai.com/plugins/build/auth)

## Extracted text segment 4

- ChatGPT displays its OAuth linking interface only when the MCP server indicates that OAuth is available or required. [Primary source](https://developers.openai.com/plugins/build/auth)
- The MCP server must verify the token, scopes, and audience on every tool call, regardless of what it advertises to the client. [Primary source](https://developers.openai.com/plugins/build/auth)

## Extracted text segment 5

- The create_doc fixture simulates a successful response without creating or storing a document. [Primary source](https://developers.openai.com/plugins/build/auth)
- The source describes a tool-level OAuth challenge that prompts ChatGPT to show its authentication interface. [Primary source](https://developers.openai.com/plugins/build/auth)
