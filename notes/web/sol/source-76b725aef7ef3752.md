---
type: document
title: "TensorRT-LLM Multimodal"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/tensor-rt-llm-multimodal.md
description: Findings from the retrieved public document.
source_sha256: 8ebec666d97c3c0d60dd000bb023cd7ea5501b9a647eb03790a0dcb02f9aff9c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's full Encode-Prefill-Decode flow gives vision encoding its own worker, separate from the prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)
- Dynamo's TensorRT-LLM backend supports both aggregated and traditional disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)

## Extracted text segment 2

- The OpenAI frontend automatically discovers workers when they register. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)
- TRT-LLM multimodal requests are parsed and re-tokenized in the Python worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/tensor-rt-llm-multimodal.md)
