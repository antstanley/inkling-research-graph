---
type: document
title: "llama.cpp/tools/completion/README.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md
description: Findings from the retrieved public document.
source_sha256: c6d809d87c293c7b6cb29fe0ea21df6b03e2e9aa0220315606ceb74cc813b551
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The llama.cpp example program runs inference with LLaMA models. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- llama.cpp offers optional 4-bit quantization. The source describes it as a way to speed up inference and reduce memory use. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- The completion CLI supports single-turn generation and ongoing conversations. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)

## Extracted text segment 2

- The llama-completion program accepts prompts directly on the command line or from a file containing one or more prompts. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- The --samplers option controls which samplers are applied during text generation and in what order. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- Builds with GPU support can offload computation for some model layers to the GPU. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)

## Extracted text segment 3

- Reverse prompts let users resume a conversation when generation encounters any configured trigger string. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- The --keep option controls how many tokens from the initial prompt survive a context reset. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- Top-k sampling restricts each next-token choice to the K highest-probability candidates. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)

## Extracted text segment 4

- Mirostat controls perplexity during text generation through a configurable target entropy and a learning rate that governs how quickly it responds to feedback. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- Prompt caching saves model state after the initial prompt and reuses it on later runs to speed up startup with long prompts. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
- The CLI accepts inline or file-based grammars to restrict the format of generated output. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/completion/README.md)
