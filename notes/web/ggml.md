---
type: document
title: ggml tensor library
resource: https://github.com/ggml-org/ggml
description: Machine-learning tensor library and upstream GGUF format publisher.
---

The repository hosts the tensor library that underlies llama.cpp and publishes the GGUF specification. The distinction matters when tracing erisinky's dependency choices: GGUF is shared across runtimes and erisinky's implementation uses Rust and Metal. [Primary document](https://github.com/ggml-org/ggml)

- [GGUF specification](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
