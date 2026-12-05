---
type: document
title: "dynamo.common"
resource: https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md
description: Findings from the retrieved public document.
source_sha256: e13e9c5b2de10bd4c2b117e183862299f0a43619f376ee2b445184bdef548367
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- AsyncEncoderCache lets concurrent requests for the same key share a single encoding operation. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- AudioLoader preserves the original sample rate when loading audio. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)

## Extracted text segment 2

- The conformance kit checks that a second cleanup call safely does nothing after the first call succeeds. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- The documentation says the scheduler emits one metrics message per iteration and sends a heartbeat after about a second without a message, including during a long forward pass. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)

## Extracted text segment 3

- ImageLoader checks an optional per-image pixel limit before decoding the image to RGB. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- LLMEngine defines the abstract interface for inference engines that process tokens. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)

## Extracted text segment 4

- LocalEmbeddingSender writes embeddings to a local file and uses the file path as the serialized request. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- MultimodalEmbeddingCacheManager indexes encoder embedding tensors by content hash and automatically evicts the least recently used entries when it exceeds capacity. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)

## Extracted text segment 5

- NixlWriteEmbeddingSender writes embeddings directly into a buffer managed by the receiver. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- QueuedRequestMetrics reports raw token totals because the effects of prefix caching become known at scheduling time. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)

## Extracted text segment 6

- Dynamo's batch video loader validates every item before creating any loading coroutines. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- Dynamo's WelfordAccumulator uses an online algorithm to compute the count, sum, and population variance. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)

## Extracted text segment 7

- Dynamo’s environment diagnostic helper masks potentially sensitive variable values by default. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- Dynamo’s default HTTP client is created on first use and shared across the process. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)

## Extracted text segment 8

- Dynamo rejects caller-supplied media passthrough options that specify model or checkpoint paths, fetch locations, or safety controls before the backend engine runs. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
- Dynamo tunes a new performance model using observations from forward passes and saves the resulting model state. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/common.md)
