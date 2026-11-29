---
type: document
title: "llama.cpp/tools/cli at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/tree/master/tools/cli
description: Findings from the retrieved public document.
source_sha256: 4ca4eeca8702586c668cc8680525498fe544b66682ad94adad43c281a2cf0f68
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- llama.cpp can read rows of selected tensors from disk as needed, including per-layer embeddings. [Primary source](https://github.com/ggml-org/llama.cpp/tree/master/tools/cli)
- The default multi-GPU split mode distributes model layers and the KV cache across GPUs and pipelines execution. [Primary source](https://github.com/ggml-org/llama.cpp/tree/master/tools/cli)

## Extracted text segment 2

- The command-line interface accepts a JSON schema to constrain generated output. [Primary source](https://github.com/ggml-org/llama.cpp/tree/master/tools/cli)
- The command-line interface provides a setting that caps how many tokens the draft model proposes for speculative decoding. [Primary source](https://github.com/ggml-org/llama.cpp/tree/master/tools/cli)

## Extracted text segment 3

- In probabilistic draft sampling, the target model verifies the draft using rejection sampling. [Primary source](https://github.com/ggml-org/llama.cpp/tree/master/tools/cli)
- The command-line configuration supports offloading draft sampling to the backend and enables it by default. [Primary source](https://github.com/ggml-org/llama.cpp/tree/master/tools/cli)
