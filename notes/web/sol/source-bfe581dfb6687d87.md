---
type: document
title: "Tool Calling"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/tool-calling.md
description: Findings from the retrieved public document.
source_sha256: 290a7e52445037beefbfe895f15cc8b60ed0f3a80478897ad8cf690065bd8f87
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo extracts tool calls from raw model output and returns them in an OpenAI-compatible response field. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/tool-calling.md)
- Dynamo defaults to its own Rust parser and can fall back to vLLM or SGLang when its registry lacks a parser for the model. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/tool-calling.md)
