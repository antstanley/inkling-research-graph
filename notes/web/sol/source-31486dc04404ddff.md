---
type: document
title: "implement adaptive-p sampler by ddh0 · Pull Request #17927 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/17927
description: Findings from the retrieved public document.
source_sha256: f27937bbc78cd3cd69e59ef2691bfc95e249a9861dbe40c6b9d5a5a5dc675cd1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Adaptive-p adjusts the token distribution to favor tokens near a configurable probability target. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17927)
- Adaptive-p updates its target at each sampling step using the configured target and an exponential moving average of the selected tokens' original probabilities. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17927)
