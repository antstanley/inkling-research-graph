---
type: document
title: "llama.cpp/docs/development/HOWTO-add-model.md at master · MrJackSpade/llama.cpp · GitHub"
resource: https://github.com/MrJackSpade/llama.cpp/blob/master/docs/development/HOWTO-add-model.md
description: Findings from the retrieved public document.
source_sha256: 175352b04d046f7085fac2c1a6c89842feba50310b88d9ebe975073578c994ee
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Python conversion script reads the model configuration, tokenizer, tensor names, and tensor data to produce GGUF metadata and tensors. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/development/HOWTO-add-model.md)
- The guide explains that llama.cpp builds a new architecture’s inference graph in the constructor of a struct derived from llm_graph_context. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/docs/development/HOWTO-add-model.md)
