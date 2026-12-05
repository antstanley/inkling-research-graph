---
type: document
title: "server: support MCP stdio by ngxson · Pull Request #26062 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/26062
description: Findings from the retrieved public document.
source_sha256: e8d7a7f63532d61b9c6dccea6188822cf91cf01fef39268c1a566eb45caf355b
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The proposed backend starts MCP subprocesses and exchanges JSON-RPC messages with them over standard input and output. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26062)
- The implementation separates byte-stream handling from JSON-RPC message handling. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26062)

## Extracted text segment 2

- The review reports that MCP tool discovery returned only the first five tools from a fixture whose response indicated a second page. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26062)
- The review reports that the MCP adapter returned empty text for both image-only and structured-content-only tool results. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26062)

## Extracted text segment 3

- llama-server can launch a child process and expose it as a built-in tool through JSON-RPC. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26062)
- The patch follows pagination during MCP tool discovery and caps the number of pages to prevent endless traversal. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26062)
