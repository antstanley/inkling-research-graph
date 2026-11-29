---
type: document
title: "llama.cpp/tools/server/README.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
description: Findings from the retrieved public document.
source_sha256: be91a9e417e8889d4324c917a55f7da355a5a50c11d29f2f965c72f663c88087
reading_scope: Full extracted publisher body
reviewed_chunks: 11
---

## Extracted text segment 1

- The llama.cpp HTTP server provides REST APIs and a built-in chat interface. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The server supports parallel decoding for multiple users. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The server runs inference on both CPUs and GPUs with F16 and quantized models. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 2

- Generation settings let users choose which samplers run and in what order. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- A JSON Schema can constrain the structure of generated output. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- Image token limits apply only to vision models with dynamic resolution. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 3

- The server can expose a Prometheus-compatible endpoint for monitoring. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The router can evict least recently used models to make room for an incoming model. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- In probabilistic speculative decoding, the target model checks draft samples using rejection sampling. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 4

- The llama-server completion endpoint generates a predicted continuation from a supplied prompt. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- With prompt caching enabled, the server compares the prompt with the previous completion and evaluates only the unseen suffix. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The source describes multimodal support as experimental and lists three endpoints that offer it: OAI-compatible chat, non-OAI-compatible completions, and non-OAI-compatible embeddings. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 5

- The apply-template endpoint formats chat messages into a single prompt string for the model. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- Prompt caching can reuse the key-value cache for a prefix shared with a previous request. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The tokenize endpoint can return token pieces alongside token IDs. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 6

- The reranking endpoint orders documents by relevance to a query and returns up to the requested number of results in both TEI and Jina formats. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The text-to-speech endpoint converts text to audio and returns WAV bytes by default. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The code infilling endpoint streams a predicted completion between a supplied prefix and suffix. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 7

- The llama.cpp Prometheus exporter reports average prompt-processing throughput in tokens per second. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The llama.cpp server can restore a slot’s prompt cache from a file. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The chat completions endpoint supports both synchronous and streaming responses. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 8

- The completion control API can end an active reasoning block and advance to the final answer when the original request enables reasoning control. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The realtime WebSocket transcribes incoming audio for models with streaming audio encoders. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The documentation reports that Hibiki translates French speech into English while listening, producing 80 ms of output audio per 80 ms of input. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 9

- The Messages API returns an assistant response and supports streaming through Server-Sent Events. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The TypeSafe-compatible API uses a decision model to answer typed questions about a supplied state. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- In router mode, llama-server dynamically loads and unloads models and forwards each request to the appropriate model instance. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 10

- The router selects a model by name, using the JSON body for POST requests and the query string for GET and WebSocket requests. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- With a device-memory margin configured, the router unloads the least recently used idle models first to make room for a new model. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- In single-model and multi-model configurations, optional idle sleep frees model and KV cache memory, and a new task reloads the model. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

## Extracted text segment 11

- Llama Chat accepts default preferences as inline JSON via --ui-config or from a JSON file via --ui-config-file. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- Preferences control whether long pasted text becomes an attachment and whether user messages render as Markdown. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- The source gives 108 as the default DPI for PDFs parsed as images and 216 as an example for dense tables. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
