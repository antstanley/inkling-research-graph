---
type: document
title: "Text-to-speech generation (TTS)"
resource: https://aistudio.google.com/docs/speech-generation.md
description: Findings from the retrieved public document.
source_sha256: b1c0a24f696828a7a4045d1f1475fb1ecebf7850b73f36f82da656cc41e49da3
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Gemini API can turn written text into spoken audio with one or multiple speakers. [Primary source](https://aistudio.google.com/docs/speech-generation.md)
- By default, Gemini text-to-speech streaming returns raw PCM chunks without container headers. [Primary source](https://aistudio.google.com/docs/speech-generation.md)

## Extracted text segment 2

- Gemini 3.8 TTS returns WAV audio by default for unary requests and raw PCM chunks by default for streaming requests. [Primary source](https://aistudio.google.com/docs/speech-generation.md)
- The Gemini TTS models automatically identify the language of the input text. [Primary source](https://aistudio.google.com/docs/speech-generation.md)

## Extracted text segment 3

- Both Gemini 3.8 TTS models use the same API schema and prompt format, so switching models requires changing one parameter. [Primary source](https://aistudio.google.com/docs/speech-generation.md)
- Gemini 3.8 TTS separates delivery directions that apply to an entire turn from inline tags for vocal events at specific points in the transcript. [Primary source](https://aistudio.google.com/docs/speech-generation.md)

## Extracted text segment 4

- The text-to-speech models take text as input and return only audio. [Primary source](https://aistudio.google.com/docs/speech-generation.md)
- The documentation says a single request can generate speech for up to two speakers using prebuilt voices. [Primary source](https://aistudio.google.com/docs/speech-generation.md)
