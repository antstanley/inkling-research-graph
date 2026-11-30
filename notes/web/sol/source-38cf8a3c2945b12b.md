---
type: document
title: "TensorRT-LLM Multimodal"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/tensor-rt-llm-multimodal.md
description: Findings from the retrieved public document.
source_sha256: c31f68bb7c399b494c7fb4ec461235809f5742478609c57abe4ae685e729ef60
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo guide covers multimodal inference with the TensorRT-LLM backend. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)
- Dynamo's full Encode-Prefill-Decode deployment uses a dedicated worker to encode images separately from prefill and decoding. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)

## Extracted text segment 2

- The OpenAI frontend discovers workers dynamically as they register. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)
- TRT-LLM multimodal flows re-tokenize requests and build model inputs in the Python worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)
