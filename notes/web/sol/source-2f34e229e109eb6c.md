---
type: document
title: "server : support typed content (vision/audio/video) input for /v1/embeddings endpoint by timothywang21 · Pull Request #29556 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/29556
description: Findings from the retrieved public document.
source_sha256: 1c73391aecc4583f707ed9c746acbb2df8da560d2b42689487fb503cc5c1382d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The pull request adds native multimodal support to the embeddings endpoint through an OpenAI-style API and keeps the legacy API available. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29556)
- Each wrapped content array is treated as a single input and produces one embedding. [Primary source](https://github.com/ggml-org/llama.cpp/pull/29556)
