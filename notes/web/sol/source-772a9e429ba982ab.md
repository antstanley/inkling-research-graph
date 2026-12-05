---
type: document
title: "llama.cpp/docs/backend/snapdragon/README.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/snapdragon/README.md
description: Findings from the retrieved public document.
source_sha256: e82390497cd77ad90c19bf864ae7f73cbfac3d5f53b81a1ea5057beab608067f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The unified llama.cpp build utility automatically pulls and runs Docker containers to cross-compile for Snapdragon targets. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/snapdragon/README.md)
- In layer-split mode, the Hexagon backend distributes model layers at load time across virtual sessions on a single physical NPU. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/snapdragon/README.md)

## Extracted text segment 2

- By default, the Hexagon backend converts internal FP32 activation tensors in HTP subgraphs to FP16 in place. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/snapdragon/README.md)
- The Hexagon backend can allocate host buffers in shared FastRPC memory to avoid copying tensors between the host and device. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/snapdragon/README.md)
