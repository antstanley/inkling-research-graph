---
type: document
title: "server : support unified cache across slots by ggerganov · Pull Request #16736 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/16736
description: Findings from the retrieved public document.
source_sha256: 974e282efef6ea20019cac58128d358e163bbc1cc28c83618b1bbc5d9988d043
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The proposed unified KV cache lets all parallel server slots share the full configured context. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16736)
- A reviewer reported that the SWA KV cache for gemma-3-27b-it-qat-Q4_0 grew from 624.00 MiB to 1872.00 MiB with the four-slot default. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16736)
