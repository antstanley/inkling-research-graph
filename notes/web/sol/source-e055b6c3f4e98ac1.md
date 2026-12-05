---
type: document
title: "Live API best practices"
resource: https://aistudio.google.com/docs/live-api/best-practices.md
description: Findings from the retrieved public document.
source_sha256: 96461e7062219e83e47df4d1a81121a7e0240e5ce1f705fe77a87d23eb2744ca
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide says the Live API server signals an interruption when the user speaks during a reply, and recommends clearing buffered playback. [Primary source](https://aistudio.google.com/docs/live-api/best-practices.md)
- The guide says the Live API bills each turn for every token in the active context window, including retained tokens from earlier turns. [Primary source](https://aistudio.google.com/docs/live-api/best-practices.md)

## Extracted text segment 2

- When the compression threshold is reached, the API drops older tokens and bills subsequent turns for retained history and new tokens. [Primary source](https://aistudio.google.com/docs/live-api/best-practices.md)
- In Proactive Audio Mode, the Live API charges for input tokens throughout listening and for output tokens only when it responds. [Primary source](https://aistudio.google.com/docs/live-api/best-practices.md)
