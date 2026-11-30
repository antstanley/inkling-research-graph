---
type: document
title: "<backend> can be vllm, sglang, trtllm, etc. based on your installation"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/tool-calling.md
description: Findings from the retrieved public document.
source_sha256: f121bb98a194e6964fd4584a9d901f8bb635570bd4719d379cec91bc179879a6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses function calling to connect to external tools and services. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/tool-calling.md)
- When given a list of available functions, Dynamo can return arguments for a selected function so the caller can execute it and use the result to enrich the prompt. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/tool-calling.md)
