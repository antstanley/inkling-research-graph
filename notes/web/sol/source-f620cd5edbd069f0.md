---
type: document
title: "Tool call support (generic + native for Llama, Functionary, Hermes, Mistral, Firefunction, DeepSeek) w/ lazy grammars by ochafik · Pull Request #9639 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/9639
description: Findings from the retrieved public document.
source_sha256: fe5154bff68a51a31eb88480491aeccea5f7a2c0503a7bf6ad706826889792fb
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The pull request provides a generic tool-calling fallback that uses JSON Schema constraints. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9639)
- Lazy grammars let models generate unconstrained text until a trigger activates grammar constraints for tool-call output. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9639)

## Extracted text segment 2

- The Jinja template work proposes using structured JSON output to support tool calls on models that lack tool-calling training. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9639)
- The pull request author reports adding tests and basic usage instructions for three models, with further work needed on Functionary Small 3.2. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9639)
