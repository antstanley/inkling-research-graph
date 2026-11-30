---
type: document
title: "vLLM Multimodal"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/v-llm-multimodal.md
description: Findings from the retrieved public document.
source_sha256: 10479e7e1f8dfc30c862790f326126f9c94326d056b67642acde831b3e978683
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In Dynamo's separate-encoder image pipeline, NATS carries the completion event and RDMA through NIXL transfers the image embeddings. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/v-llm-multimodal.md)
- In Dynamo's aggregated video pipeline, the video encoder decodes the input into raw frames and sends them directly to the prefill and decode worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/v-llm-multimodal.md)

## Extracted text segment 2

- Qwen2-Audio uses audio embeddings only during prefill. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/v-llm-multimodal.md)
- Dynamo requires the Python Processor for all disaggregated multimodal serving configurations. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/multimodality-support/v-llm-multimodal.md)
