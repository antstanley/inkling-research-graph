---
type: document
title: "presets: refactor, allow cascade presets from different sources, add global section by ngxson · Pull Request #18169 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/18169
description: Findings from the retrieved public document.
source_sha256: 6b31aad88b794630e8fb0eb4bd57c22b9ea869537f63a0f75e4b7aec38992779
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The pull request unifies server model and preset loading by creating base presets from cached and local models. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18169)
- The tester reported that the command-line context size of 1024 overrode the model-specific INI setting of 131072. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18169)
