---
type: document
title: "llama.cpp/tools/server/README-dev.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README-dev.md
description: Findings from the retrieved public document.
source_sha256: a5b4a2b003eb07b33fed95dda3f4ecd440211262231fff9414ff359cc09c400b
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The llama-server technical overview is written for maintainers and contributors. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README-dev.md)
- Router mode sends each request to a backend instance selected by the requested model. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README-dev.md)

## Extracted text segment 2

- The router’s model management API uses the existing model cache to keep the model list up to date. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README-dev.md)
- During sleep mode, selected read-only endpoints serve cached responses, and inference requests wake the server. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README-dev.md)
