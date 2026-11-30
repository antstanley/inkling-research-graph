---
type: document
title: "SGLang Multimodal"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/sg-lang-multimodal.md
description: Findings from the retrieved public document.
source_sha256: e8f14da6faf82a367176eacbe71699e1a826593e712f1bcbeb283e99a3d03382
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- SGLang multimodal supports EPD, E/PD, and E/P/D serving and uses NIXL over RDMA for zero-copy tensor transfer in disaggregated modes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/sg-lang-multimodal.md)
- In aggregated serving, SGLang’s internal multimodal processor fetches, loads, and encodes images and expands the image tokens. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/sg-lang-multimodal.md)

## Extracted text segment 2

- SGLang multimodal support is limited to image-based vision-language models. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/sg-lang-multimodal.md)
- The vision encoder runs for every request because the implementation does not accept precomputed embeddings. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/multimodality-support/sg-lang-multimodal.md)
