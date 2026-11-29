---
type: document
title: "Interactions API: Breaking changes migration guide (May 2026)"
resource: https://aistudio.google.com/docs/interactions-breaking-changes-may-2026.md
description: Findings from the retrieved public document.
source_sha256: d0acc57acaf8a873cb9b88ac4af2c218b415dafad0fb527b8e5746396e79f71c
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The new Interactions API schema replaces the flat outputs array with a steps array that records each turn as a structured timeline. [Primary source](https://aistudio.google.com/docs/interactions-breaking-changes-may-2026.md)
- The Interactions API moves all output format settings into response_format and removes response_mime_type. [Primary source](https://aistudio.google.com/docs/interactions-breaking-changes-may-2026.md)

## Extracted text segment 2

- In the new Interactions API schema, stateless clients carry history forward by passing prior response steps in the next request's input and appending the new turn as a user_input step. [Primary source](https://aistudio.google.com/docs/interactions-breaking-changes-may-2026.md)
- The updated Interactions API accepts an array of response_format entries to request multiple output modalities in a single call. [Primary source](https://aistudio.google.com/docs/interactions-breaking-changes-may-2026.md)

## Extracted text segment 3

- The updated Interactions API returns response content in the steps array. [Primary source](https://aistudio.google.com/docs/interactions-breaking-changes-may-2026.md)
- The updated Interactions API uses an array of response format entries for requests with multiple output modalities. [Primary source](https://aistudio.google.com/docs/interactions-breaking-changes-may-2026.md)
