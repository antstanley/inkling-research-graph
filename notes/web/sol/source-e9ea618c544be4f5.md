---
type: document
title: "Samplers: Remove ability to specify \"full-context windows\" from history-based samplers by ORippler · Pull Request #26524 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/26524
description: Findings from the retrieved public document.
source_sha256: 38c3705e72b7d4484cc8c8daf5767ef89c532865abf1c1341ad14928a7e4a962
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Backend sampling initializes samplers before the context is fully available, so the pull request removes the full-context option for history penalties. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26524)
- DRY sampling applies an exponentially increasing penalty to each token that extends a previously seen multi-token pattern beyond the configured length. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26524)
