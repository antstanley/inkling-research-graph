---
type: document
title: "WebSocket Mode | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/websocket-mode
description: Findings from the retrieved public document.
source_sha256: 06f1ab636412208b7be2b8729f1311163b7ae454ad8d118721a67d6b97ca86e1
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Responses API can run multiple conversations concurrently over a single persistent WebSocket connection. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)
- The source reports up to roughly 40% faster end-to-end execution with WebSocket mode for workflows with 20 or more tool calls. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)

## Extracted text segment 2

- The service caches recent response state in memory on the active WebSocket connection, with each stream lane retaining its latest cached response. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)
- The standalone compaction endpoint returns a compacted input window that a WebSocket client can use to start a new response chain. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)

## Extracted text segment 3

- On a single WebSocket connection, requests with the same stream ID run in submission order, while requests with different stream IDs can run concurrently. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)
- The source specifies a limit of 16 active responses per connection across named and default streams. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)

## Extracted text segment 4

- Requests on a single WebSocket stream run sequentially in arrival order, while requests on separate streams can run concurrently. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)
- The source states that WebSocket connections last up to 60 minutes and that closing a connection clears the connection-local cache for every lane. [Primary source](https://developers.openai.com/api/docs/guides/websocket-mode)
