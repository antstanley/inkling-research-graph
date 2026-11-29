---
type: document
title: "rpc : register backend devices by rgerganov · Pull Request #11262 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/11262
description: Findings from the retrieved public document.
source_sha256: 25267b92aadb699c2fef571f08c95612e0a3001856d44860152a44bc7367373f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The proposed change registers RPC devices early to keep RPC-specific details out of llama model structures. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11262)
- The source proposes making ggml_backend_device_register() part of the public API to address issue #10609. [Primary source](https://github.com/ggml-org/llama.cpp/pull/11262)
