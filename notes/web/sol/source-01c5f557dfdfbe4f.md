---
type: document
title: "llama.cpp/docs/function-calling.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md
description: Findings from the retrieved public document.
source_sha256: 54d297cd217ce1acc9125c8b96f5c3de5bdc5121db3d909f161ea93e344eb387
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The chat.h header adds OpenAI-style function calling to llama-server when the server starts with the --jinja flag. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md)
- Tool calling falls back to the generic handler when no native handler recognizes the chat template. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md)

## Extracted text segment 2

- The guide lists chat template overrides for models that need a specific template to support tool calling. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md)
- The guide cautions that aggressive KV cache quantization can substantially degrade tool-calling performance. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md)
