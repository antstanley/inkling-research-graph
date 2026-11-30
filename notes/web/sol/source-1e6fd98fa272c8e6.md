---
type: document
title: "Realtime client events | OpenAI API Reference"
resource: https://developers.openai.com/api/reference/resources/realtime/client-events
description: Findings from the retrieved public document.
source_sha256: a1cfb8678ed6e82602b25ddc3a07b0323fd4888767ffb4faeeddc2a590274738
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- The Realtime server acknowledges a session.update with a session.updated event containing the complete configuration after the update. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)
- Semantic voice activity detection estimates whether the user has finished speaking and adjusts its timeout based on that estimate. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)

## Extracted text segment 2

- The Realtime API counts tool calls toward the output token limit for a single assistant response. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)
- Realtime sessions return audio with a transcript by default and can be configured for text-only responses. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)

## Extracted text segment 3

- The Realtime API can record session traces in the Traces Dashboard. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)
- Semantic voice activity detection estimates whether the user has finished speaking and adjusts the timeout based on that estimate. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)

## Extracted text segment 4

- Semantic VAD runs on the server and uses a model to detect when a user has finished speaking. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)
- Committing buffered input audio creates a user message in the conversation and triggers transcription when it is enabled. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)

## Extracted text segment 5

- The conversation.item.retrieve event asks the server for its representation of an existing conversation item. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)
- Truncating a previous assistant message's audio deletes its server-side text transcript. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)

## Extracted text segment 6

- The prompt cache breakpoint marks where a reusable prefix ends. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)
- The response.cancel event stops an in-progress response. [Primary source](https://developers.openai.com/api/reference/resources/realtime/client-events)
