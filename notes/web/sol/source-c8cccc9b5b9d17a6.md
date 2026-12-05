---
type: document
title: "server: split HTTP into its own interface by ngxson · Pull Request #17216 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/17216
description: Findings from the retrieved public document.
source_sha256: eabddc8075d3d0d8e6b9ae8a7e108669dd7f7905d5c4ab95df1cd5fc2db1eccf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Each endpoint handler returns a response generator that supports streaming and non-streaming modes. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17216)
- In streaming mode, each successful call to next() yields a response chunk, and a false return ends the stream. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17216)
