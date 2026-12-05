---
type: document
title: "Prompting Realtime models | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/voice-prompting
description: Findings from the retrieved public document.
source_sha256: ccc7266a0df7abcbb8eb4290f0b1d72306114466de1e9f1da848634dce96a4de
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- The guide reports that gpt-realtime-2 expands the realtime context window from 32k to 128k tokens. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The guide describes preambles as brief spoken updates that a voice agent can give while reasoning, looking up information, or using a tool. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)

## Extracted text segment 2

- A no-op wait tool lets a voice agent continue listening silently when it hears background noise, hold music, or a side conversation. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The gpt-realtime-2 API labels output phases so applications can distinguish intermediate commentary from the completed answer within a single turn. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)

## Extracted text segment 3

- The guide reports that gpt-realtime-2 increases the Realtime API context window from 32,000 to 128,000 tokens. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The guide distinguishes playback speed, which the API parameter controls, from speaking cadence, which prompt instructions can shape. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)

## Extracted text segment 4

- The source reports that gpt-realtime-1.5 pronounced SQL as “sequel” after receiving reference pronunciation instructions. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The source reports that gpt-realtime-1.5 asked for clarification after a loud cough and unclear audio when prompted to handle unclear input. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)

## Extracted text segment 5

- The outage lookup checks a service address and returns the outage status and an estimated resolution time when applicable. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The guide describes setting confirmation and spoken preamble rules separately for each tool. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)

## Extracted text segment 6

- In the voice architecture described, a text model handles planning and policy lookups, and a realtime model rewrites its output for speech before generating audio. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The source describes a conversation state machine that stores dialogue states and their transitions in JSON so the flow can be versioned and compared over time. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)

## Extracted text segment 7

- The conversation flow updates the system prompt and available tools as the session moves between states. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The Java example checks that the current state has met its exit conditions before sending a session update for the next phase. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)

## Extracted text segment 8

- The sample voice agent moves from identity verification to booking a technician visit. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
- The guide defines when a Realtime voice agent should hand off to a human, including when the user explicitly requests one. [Primary source](https://developers.openai.com/api/docs/guides/voice-prompting)
