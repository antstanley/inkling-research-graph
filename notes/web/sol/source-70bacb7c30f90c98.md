---
type: document
title: "server : refactor middleware and /health endpoint by ngxson · Pull Request #9056 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/9056
description: Findings from the retrieved public document.
source_sha256: f4b9fc4a0a88761ee7a043ab8091a79430146f47728f57f6ea5fa6a8fc6ca235
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The proposal assigns health reporting to /health and slot-state reporting to /slots. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9056)
- The source says middleware returns HTTP 503 for requests to any endpoint while the model is loading. [Primary source](https://github.com/ggml-org/llama.cpp/pull/9056)
