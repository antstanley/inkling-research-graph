---
type: document
title: "Guardrails and human review | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
description: Findings from the retrieved public document.
source_sha256: 56355425ec3da16c9f1efd75fbee817d079a1ca2fc9a88573eee183b78483d64
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In an SDK agent chain, input guardrails run on the first agent, while output guardrails run on the agent that produces the final response. [Primary source](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)
- When a tool call requires approval, the SDK pauses the run and returns state that the application can use to resume the same run after review. [Primary source](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)
