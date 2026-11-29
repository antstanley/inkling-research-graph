---
type: document
title: "Configuring Agents | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/agents-api/configuration
description: Findings from the retrieved public document.
source_sha256: c203f958e21f32320063d7324905fdfe301c34cba7235699f47bc41a6057288f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Saved agent settings are copied when a session is created, so saved-agent updates affect only new sessions. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/configuration)
- Session-specific overrides replace supplied object and array fields in full, including the tool list. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/configuration)

## Extracted text segment 2

- The session environment determines where the agent executes commands and works with files. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/configuration)
- A request to change the review mode returns HTTP 409 Conflict if the main task is active or input submission is still settling. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/configuration)
