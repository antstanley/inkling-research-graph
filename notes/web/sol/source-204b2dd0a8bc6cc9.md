---
type: document
title: "ggml : add support for dynamic loading of backends by slaren · Pull Request #10469 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/10469
description: Findings from the retrieved public document.
source_sha256: 2de34a4f590294b00fe0d284f3f3fc82908b9737df3727f55a1977d279b79d9b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The change lets ggml load backends dynamically at runtime without linking them into the application at build time. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10469)
- The CUDA backend reports which architectures were included in the build and which build flags were used. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10469)
