---
type: document
title: "Migrate to GPT-Live | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/live-migration
description: Findings from the retrieved public document.
source_sha256: c2f5cf6333fb3b21933a72c6f3fe3790ff16bb9f7dcab8585938279487704079
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- GPT-Live listens and speaks, while a backend decides how to complete tasks and which tools to call. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)
- With Responses delegation, the application runs custom functions, enforces permissions, and returns function results to the backend model. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)

## Extracted text segment 2

- The Live prompt governs the voice assistant’s identity, speaking style, disclosures, and response to interruptions. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)
- Delegation leaves audio transfer to the application when the backend needs the call audio. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)

## Extracted text segment 3

- GPT-Live provides the voice interface and delegates task execution to the existing agent. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)
- The application builds the delegated agent's input from caller and assistant transcripts and its own task records. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)

## Extracted text segment 4

- The migration guidance calls for repeated comparisons against representative conversations from the current application, using consistent scenarios, backend tools, and success criteria. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)
- The guidance recommends checking conversation state, audio playback, and backend task state separately when a user interrupts the voice assistant. [Primary source](https://developers.openai.com/api/docs/guides/live-migration)
