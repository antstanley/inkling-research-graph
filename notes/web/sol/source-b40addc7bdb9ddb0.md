---
type: document
title: "Multi-agent | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/agents-api/multi-agent
description: Findings from the retrieved public document.
source_sha256: adc00c4698d93dcdf0c577a33b298ea5bd91a67254e12db264cc436ac22753e8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Subagents can run in parallel, each with its own context. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/multi-agent)
- The coordinator and its subagents use the same filesystem when the session has an environment. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/multi-agent)

## Extracted text segment 2

- The source identifies which agent executed a command by retrieving the command’s turn within its session. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/multi-agent)
- A null subagent_id on the retrieved turn indicates that the main agent executed the command. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/multi-agent)
