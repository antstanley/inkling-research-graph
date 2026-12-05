---
type: document
title: "server: introduce API for serving / loading / unloading multiple models by ngxson · Pull Request #17470 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/17470
description: Findings from the retrieved public document.
source_sha256: 064a7c1779d29e4a1d4ec7b20e6f03a65715b3bbd3a5526c059f57cf44b6c59f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The experimental llama-server feature supports multiple models and automatically loads a requested model on demand by default. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17470)
- The multi-model implementation uses a router process to launch child processes that run model inference. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17470)
