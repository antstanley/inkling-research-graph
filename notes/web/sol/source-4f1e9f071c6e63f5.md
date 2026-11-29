---
type: document
title: "Building MCP servers for plugins and API integrations | OpenAI API"
resource: https://developers.openai.com/api/docs/mcp
description: Findings from the retrieved public document.
source_sha256: 408d60a7f14ddeea6b7d82fac25237ff25c529265ad7828cfd07f5407580f8ed
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The guide shows how to connect a private vector store to ChatGPT, Codex, and the API through a remote MCP server. [Primary source](https://developers.openai.com/api/docs/mcp)
- The MCP fetch tool takes a unique document identifier and returns the complete text of the corresponding search result. [Primary source](https://developers.openai.com/api/docs/mcp)

## Extracted text segment 2

- The vector store search tool returns a file ID, title, and citation URL for each matching document. [Primary source](https://developers.openai.com/api/docs/mcp)
- The Python fetch tool assembles the full document text by joining the content chunks returned by the vector store. [Primary source](https://developers.openai.com/api/docs/mcp)

## Extracted text segment 3

- The sample MCP server exposes two read-only tools for searching and retrieving documents. [Primary source](https://developers.openai.com/api/docs/mcp)
- The source identifies unintended disclosure of private data to an external destination as a possible consequence of prompt injection. [Primary source](https://developers.openai.com/api/docs/mcp)

## Extracted text segment 4

- The source says ChatGPT requires manual confirmation before write actions can be taken in any conversation. [Primary source](https://developers.openai.com/api/docs/mcp)
- The source says MCP servers may receive sensitive information that users shared earlier when ChatGPT includes it in a query. [Primary source](https://developers.openai.com/api/docs/mcp)
