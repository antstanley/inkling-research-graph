---
type: document
title: "Observability and usage | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/agents-api/observability
description: Findings from the retrieved public document.
source_sha256: 2a7a494619e9255fa72d635a75383bb4581fa15f7b2778a9f56fd36bf0f9b1da
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Each agent session provides an event stream for monitoring activity in real time. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/observability)
- Session logs let users review recorded token usage for turns from both the root agent and its subagents. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/observability)

## Extracted text segment 2

- A turn’s subagent ID identifies the delegated agent that ran the command. A null ID indicates root-agent work. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/observability)
- Prompt caching can reuse earlier processing when successive model calls share the same prompt prefix. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/observability)
