---
type: document
title: "Conversation state | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/conversation-state
description: Findings from the retrieved public document.
source_sha256: 5338bbbe10355ce2067834c183c50c8a2bdb0466ff14d94d99343099472e2be6
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Applications can maintain context across stateless text generation requests by including prior conversation messages in each new request. [Primary source](https://developers.openai.com/api/docs/guides/conversation-state)
- For stateless reasoning requests, reusing the full Responses API output preserves reasoning items and assistant message phase values. [Primary source](https://developers.openai.com/api/docs/guides/conversation-state)

## Extracted text segment 2

- The Conversations API preserves conversation state in an object that can be reused across sessions, devices, or jobs. [Primary source](https://developers.openai.com/api/docs/guides/conversation-state)
- The Responses API can carry context into a follow-up request through the previous_response_id parameter. [Primary source](https://developers.openai.com/api/docs/guides/conversation-state)

## Extracted text segment 3

- The Responses API caches recent responses in memory on each WebSocket connection to reduce continuation latency. [Primary source](https://developers.openai.com/api/docs/guides/conversation-state)
- The source lists a 128,000-token total context window for gpt-4o-2024-08-06. [Primary source](https://developers.openai.com/api/docs/guides/conversation-state)
