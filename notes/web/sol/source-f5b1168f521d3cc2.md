---
type: document
title: "Misc. bug: [SERVER] Multiple slots, generation speed is degraded after each generation/slot used · Issue #10860 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/issues/10860
description: Findings from the retrieved public document.
source_sha256: 30b1c83bf8be2cb6d6b0f729c5b1d0189595c2c6edf9c20349ae7fd08d4ec63c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The issue reporter observed progressively slower generation when sending prompts sequentially to llama-server with three or more slots configured. [Primary source](https://github.com/ggml-org/llama.cpp/issues/10860)
- A developer attributed the slowdown to the unified KV cache, which retains context from all slots and grows as requests are processed. [Primary source](https://github.com/ggml-org/llama.cpp/issues/10860)
