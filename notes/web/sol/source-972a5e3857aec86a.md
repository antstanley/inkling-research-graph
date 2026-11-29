---
type: document
title: "llama.cpp/grammars/README.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md
description: Findings from the retrieved public document.
source_sha256: 2247c824edd097c6c62e056fc37e5415b938cd7f518c6f0084cbd0acac4292bc
reading_scope: Extracted publisher prose
---

- llama.cpp uses GBNF grammars to constrain generated output, for example to produce valid JSON. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md)
- The root rule defines the pattern that the entire generated output must match. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md)
- llama.cpp can convert supported JSON Schema features into GBNF grammars. The converter silently skips unsupported features. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md)
