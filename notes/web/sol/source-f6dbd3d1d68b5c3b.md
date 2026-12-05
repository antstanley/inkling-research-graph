---
type: document
title: "server : add [DONE] event to /chat/completions stream response by VoidIsVoid · Pull Request #9459 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/9459
description: Findings from the retrieved public document.
source_sha256: 30f3238dbaf76e4436f0a735ede5f7ef8f1dc002f89721a562db8d426ea401a9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenAI’s chat completions endpoint sends a final marker that some compatible clients use to detect the end of the stream. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9459)
- The reviewer confirmed that the implementation lacked OpenAI’s end-of-stream marker. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9459)
