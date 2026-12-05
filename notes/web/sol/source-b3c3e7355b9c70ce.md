---
type: document
title: "Reasoning Parsing (Dynamo)"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/reasoning/reasoning-parsing-dynamo.md
description: Findings from the retrieved public document.
source_sha256: 297a3c48c9f29ba151c48108f191132465b767e08320a6461f957854fec8b317
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo can separate a model’s reasoning from its user-facing answer by placing the reasoning in a dedicated reasoning_content field. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/reasoning/reasoning-parsing-dynamo.md)
- When a model emits both reasoning and tool calls, Dynamo separates the reasoning first and then parses tool calls from the remaining assistant output. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/reasoning/reasoning-parsing-dynamo.md)
