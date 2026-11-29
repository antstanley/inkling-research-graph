---
type: document
title: "Prompt caching | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/prompt-caching
description: Findings from the retrieved public document.
source_sha256: 4a8eb97889537997e37ba043b78c0a82cac2104618914722715d5090304dab7b
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- When a later request matches a cached prompt prefix, the model can reuse the saved intermediate state for that prefix. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)
- The source gives 1,024 tokens as the minimum cacheable prompt length for GPT-5.6 and later models. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)

## Extracted text segment 2

- A prompt cache breakpoint covers all input preceding its position. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)
- When cache writes overlap within a request, the source says each covered token is billed once at the longest selected lifetime that covers it. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)

## Extracted text segment 3

- On GPT-5.6 and later, applications can use an optional prompt cache key to track cached token usage and billing separately for each customer, user, or workspace. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)
- The source reports that one single-turn judging deployment achieved a token cache-hit rate of about 70% by caching a shared grading rubric and labeled examples. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)

## Extracted text segment 4

- Each agent turn appends messages, tool calls, and results while preserving earlier context, allowing the reusable prompt prefix to grow. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)
- The source reports a token cache-hit rate above 90 percent in one example deployment. [Primary source](https://developers.openai.com/api/docs/guides/prompt-caching)
