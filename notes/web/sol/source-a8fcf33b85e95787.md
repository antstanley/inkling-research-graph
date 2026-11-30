---
type: document
title: "Audio transcription"
resource: https://aistudio.google.com/docs/transcribe.md
description: Findings from the retrieved public document.
source_sha256: ad8db38d762dbbcb105c2338288f36f7da6db5156a3b43411c4b07fcdd8482b4
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Gemini API uses Gemini 3.5 Transcribe to turn recorded speech into written text. [Primary source](https://aistudio.google.com/docs/transcribe.md)
- By default, Gemini 3.5 Transcribe identifies the spoken language and adapts when speakers switch languages. [Primary source](https://aistudio.google.com/docs/transcribe.md)

## Extracted text segment 2

- Word-level timestamps mark when each recognized word begins and ends in the audio. [Primary source](https://aistudio.google.com/docs/transcribe.md)
- A single transcription request can return both speaker labels and timestamps for individual words. [Primary source](https://aistudio.google.com/docs/transcribe.md)

## Extracted text segment 3

- Sequential voice edits in the unary API use each turn's output text as the source text for the next request. [Primary source](https://aistudio.google.com/docs/transcribe.md)
- In Live API Smart mode, the server uses the latest finalized transcript as the source text for the next turn. [Primary source](https://aistudio.google.com/docs/transcribe.md)

## Extracted text segment 4

- The documentation says audio processing is capped at 30 minutes when speaker diarization or word-level timestamps are enabled. [Primary source](https://aistudio.google.com/docs/transcribe.md)
- The documentation says speaker diarization supports up to eight speakers and treats attribution for three or more speakers as experimental. [Primary source](https://aistudio.google.com/docs/transcribe.md)
