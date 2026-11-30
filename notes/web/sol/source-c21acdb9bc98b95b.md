---
type: document
title: "Programmatic Tool Calling | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling
description: Findings from the retrieved public document.
source_sha256: 1aca71769d3362658ebeca43c24eca14f808496dc417ad1a13e1f859131184ca
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Programmatic Tool Calling lets models use JavaScript to run tool calls concurrently. [Primary source](https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling)
- OpenAI gives each generated program its own isolated V8 runtime. [Primary source](https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling)

## Extracted text segment 2

- The example uses programmatic tool calling to compare available inventory with requested units for the same SKU. [Primary source](https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling)
- The examples preserve caller metadata in tool results so the runtime can resume the program that made the call. [Primary source](https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling)

## Extracted text segment 3

- The Agents API enables Programmatic Tool Calling by default in its managed harness and exposes the agent’s existing tools to generated JavaScript. [Primary source](https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling)
- The source says Programmatic Tool Calling can reduce how much intermediate tool output enters the model’s context, with savings depending on the task and tool responses. [Primary source](https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling)
