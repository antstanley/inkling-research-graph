---
type: document
title: "Migrate to the Responses API | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/migrate-to-responses
description: Findings from the retrieved public document.
source_sha256: 1eeab6baa6fe0d1e292cbcc8d6c851359169417d6e6e0aa7828bd20eda5bac74
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The Responses API supports both text and images natively. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)
- The source reports a 3% improvement on SWE-bench for the Responses API over Chat Completions in internal evaluations using the same prompt and setup. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)

## Extracted text segment 2

- The Responses API uses arrays of typed items for input and output, with messages as one supported item type. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)
- The Responses API supports persistent conversation state through the Conversations API. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)

## Extracted text segment 3

- The Responses API supports multi-turn conversations by accepting earlier response output as part of a later request. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)
- The source states that the API bills all earlier input tokens in a response chain as input tokens when using previous_response_id. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)

## Extracted text segment 4

- The Responses API represents tool calls and their outputs as separate item types linked by a shared call_id. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)
- The Responses API defines Structured Outputs under text.format, replacing the response_format field used in Chat Completions. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)

## Extracted text segment 5

- The Responses API lets callers choose which tools the model can use. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)
- According to the migration guide, prior input tokens in a Responses chain continue to be billed as input. [Primary source](https://developers.openai.com/api/docs/guides/migrate-to-responses)
