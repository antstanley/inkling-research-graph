---
type: document
title: "Introduction to Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.1.1/getting-started/introduction.md
description: Findings from the retrieved public document.
source_sha256: 751a0324c89ce43fe27c5b7e77cc4046d936798da2995affd7be2538d0ce2410
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo can run prefill and decode on separate devices so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/getting-started/introduction.md)
- Dynamo routes inference requests using worker load and existing KV cache hits to reuse precomputed state. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/getting-started/introduction.md)

## Extracted text segment 2

- If a worker fails during inference, Dynamo can transfer the active request to a healthy worker and preserve the generation state accumulated so far. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/getting-started/introduction.md)
- Dynamo sheds load by returning HTTP 503 for new requests when workers are overloaded, using configurable limits for KV cache utilization and prefill tokens. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/getting-started/introduction.md)
