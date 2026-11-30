---
type: document
title: "Server-side controls | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/voice-server-controls
description: Findings from the retrieved public document.
source_sha256: 9065e0a5b60a2b726d63e86ad4180960e3f6f9f3e625e925257de357cf607792
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A server-side WebSocket carries events and commands for an existing GPT-Live session while WebRTC or SIP carries the primary audio. [Primary source](https://developers.openai.com/api/docs/guides/voice-server-controls)
- The source states that each sideband attachment replays events from the prior three seconds before delivering new events. [Primary source](https://developers.openai.com/api/docs/guides/voice-server-controls)

## Extracted text segment 2

- For pre-playback guardrail checks, the application holds each speech segment and plays its original audio only after approval. [Primary source](https://developers.openai.com/api/docs/guides/voice-server-controls)
- A Realtime sideband connection lets the application server monitor a session, update instructions, and respond to tool calls while the client stays connected. [Primary source](https://developers.openai.com/api/docs/guides/voice-server-controls)
