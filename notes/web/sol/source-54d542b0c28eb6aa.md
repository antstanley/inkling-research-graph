---
type: document
title: "GPU - vLLM"
resource: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
description: Findings from the retrieved public document.
source_sha256: 0a2173ce16779aca672a455d86880823f34606d896d134d85bc4e28efeb8a44b
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The documentation lists ROCm 6.3 as the minimum version for AMD GPU support in vLLM. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)
- vLLM-Metal uses MLX as its compute backend. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)

## Extracted text segment 2

- vLLM’s nightly ROCm wheels let users test code before the next release. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)
- vLLM’s Python-only build reuses compiled libraries and the Rust frontend binary from a prebuilt wheel. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)

## Extracted text segment 3

- The Python-only vLLM installer selects a prebuilt wheel variant that matches the local ROCm version. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)
- vLLM’s Docker image includes CUDA compatibility libraries for supported NVIDIA GPUs with older host drivers. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)

## Extracted text segment 4

- AMD’s prebuilt vLLM image was designed to validate inference performance on the Instinct MI300X. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)
- vLLM provides beta pipeline parallelism for online serving on Intel XPU. [Primary source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)
