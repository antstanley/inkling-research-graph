---
type: document
title: "common, server : report model input/output modalities in GET /models by angt · Pull Request #29987 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/29987
description: Findings from the retrieved public document.
source_sha256: 2e212f367188e0f6e2c05537649976a17b0ef0f38787ae3cbfb933a518d4309f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The proposal adds an architecture object to both model listing endpoints to report each model’s input and output modalities. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29987)
- The review suggests passing a server_model_architecture struct internally and using its to_json() method to serialize it. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29987)
