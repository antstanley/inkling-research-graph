---
type: document
title: "Background mode | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/background
description: Findings from the retrieved public document.
source_sha256: 52e7b7d3a3fcab85d55a3042588d275c594bcfc0bdaf125fd00dd976b1e090cf
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Background mode runs long-running Responses API requests asynchronously, including requests in multi-step agent workflows. [Primary source](https://developers.openai.com/api/docs/guides/background)
- The API encrypts temporarily stored request content at rest across all background completion windows. [Primary source](https://developers.openai.com/api/docs/guides/background)

## Extracted text segment 2

- Canceling the same background response again returns its final Response object. [Primary source](https://developers.openai.com/api/docs/guides/background)
- After a connection drop, a background response stream resumes after the last event the client received. [Primary source](https://developers.openai.com/api/docs/guides/background)
