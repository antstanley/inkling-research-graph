---
type: document
title: "llama.cpp/tools/server/README.md at master · MrJackSpade/llama.cpp · GitHub"
resource: https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md
description: Findings from the retrieved public document.
source_sha256: 87ab3f16d76f3fe671b75830b1a12dd1bc8e4f3e8eb790e68d386c6547a773f1
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- The llama.cpp server handles model inference through REST APIs and a web interface. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)
- The server can distribute a model across multiple GPUs using layer, row, or experimental tensor splitting. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 2

- A JSON schema can constrain the structure of generated output. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)
- The server can share one key-value cache buffer across all sequences. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 3

- The server can hold the mixture-of-experts weights for a configurable number of initial draft-model layers in CPU memory. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)
- With prompt caching enabled, the completion endpoint compares the prompt with the previous completion and evaluates only the unseen suffix. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 4

- The server can reuse cached state for the prompt prefix shared by consecutive requests and process only the suffix that differs. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)
- The chat template endpoint formats a conversation as a single prompt string and returns that string directly. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 5

- The embeddings endpoint returns an unnormalized vector for each input token when pooling is disabled. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)
- The server exposes the average generation rate in tokens per second as a Prometheus gauge. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 6

- In router mode, llama-server forwards each request to the model instance selected by the requested model name. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)
- The token-counting endpoint reports the number of tokens in a request without generating a response. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/server/README.md)
