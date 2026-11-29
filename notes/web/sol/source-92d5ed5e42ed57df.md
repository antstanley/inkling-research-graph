---
type: document
title: "llama.cpp/docs/backend/OPENVINO.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md
description: Findings from the retrieved public document.
source_sha256: adf8b5ad32742ecf578dceb014597695afba816a7b7e15a5fb1fc985dfcf1cc6
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The llama.cpp OpenVINO backend uses the same GGUF model files across Intel CPUs, GPUs, and NPUs. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)
- The OpenVINO backend compiles the translated model for the target device and caches the compiled model. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)

## Extracted text segment 2

- The Windows batch script installs prerequisites, downloads and extracts the OpenVINO runtime, and builds llama.cpp with Ninja. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)
- The OpenVINO backend converts and compiles a model for the selected device on its first run. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)

## Extracted text segment 3

- The llama.cpp OpenVINO backend runs on the CPU by default. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)
- The OpenVINO backend stores compiled models on disk for reuse across runs. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)

## Extracted text segment 4

- The Llama.cpp OpenVINO backend supports a subset of GGML operations and is currently limited to text-only models. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)
- In multi-GPU configurations, the OpenVINO backend routes copies between GPUs through host memory. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md)
