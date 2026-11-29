---
type: document
title: "Migrating to the Interactions API"
resource: https://aistudio.google.com/docs/migrate-to-interactions.md
description: Findings from the retrieved public document.
source_sha256: 01acbc289bd5f3cf5746b71af8e52f4614a4a632c0ff3d9cda6488f75d56acad
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The guide explains how to move Gemini requests from generateContent to the Interactions API. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
- The Interactions API saves interactions by default so the server can maintain state across conversation turns. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)

## Extracted text segment 2

- Both generateContent and the Interactions API accept text, images, and video as inputs. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
- The Interactions API exposes generated content in a model_output step in the interaction timeline. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)

## Extracted text segment 3

- The Interactions API uses the top-level response_format field to configure output formats. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
- The Interactions API records a server-side tool call and its result as separate steps in the response timeline. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)

## Extracted text segment 4

- The generateContent API returns function calls inside the response candidates. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
- The Interactions API records tool calls and their results as separate steps in the interaction timeline. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)

## Extracted text segment 5

- The Interactions API enables streaming on the same endpoint by setting the stream field to true in the request body. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
- The Interactions API uses Server-Sent Events with specialized delta types to report execution steps as they happen. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)

## Extracted text segment 6

- In generateContent streams, each function call arrived in full in a single chunk. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
- The Interactions API emits function call arguments one character at a time through arguments_delta events. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)

## Extracted text segment 7

- In the REST example, the first stream ends with requires_action because the model is waiting for the weather function result. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
- The example shows the client submitting the function result with the prior interaction ID, opening a second stream for the model's reply. [Primary source](https://aistudio.google.com/docs/migrate-to-interactions.md)
