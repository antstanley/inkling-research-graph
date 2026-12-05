---
type: document
title: "server: reject partial media truncation by he-yufeng · Pull Request #24076 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/24076
description: Findings from the retrieved public document.
source_sha256: b0fc228424cda1f8de898ecfa308b8dd1e36c3c3d825be943fdf08005593b726
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The patch makes keep_first validate the cut position so truncation cannot split a media chunk. [Primary source](https://github.com/ggml-org/llama.cpp/pull/24076)
- A reviewer reported that tinygemma3 reprocessed the entire prompt and returned HTTP 200 on the second request both with and without the fix. [Primary source](https://github.com/ggml-org/llama.cpp/pull/24076)
