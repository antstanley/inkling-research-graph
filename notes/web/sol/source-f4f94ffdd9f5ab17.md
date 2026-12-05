---
type: document
title: "vLLM Local Deployment Examples"
resource: https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md
description: Findings from the retrieved public document.
source_sha256: 48218fc76551e068cf99436ff5d43fd4ceb3b5ce62568ffde7e12b2dda091b11
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The baseline local text generation example uses one vLLM worker for both prefill and decoding. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)
- Dynamo’s frontend routes multimodal requests based on how much of their text and media is already cached. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)

## Extracted text segment 2

- The KV-aware load balancing example places two workers behind a KV router and publishes cache events over ZeroMQ to support prefix-aware request placement. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)
- The disaggregated inference example runs prefill and decode on separate vLLM workers and uses NIXL to transfer the KV cache between them. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)

## Extracted text segment 3

- In Dynamo's two-worker multimodal topology, the prefill worker handles vision encoding as well as prefill. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)
- Dynamo uses cache events reported by workers to route requests across separate prefill and decode pools. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)

## Extracted text segment 4

- Nemotron Audex generates speech codec tokens in its first stage and decodes them into 16 kHz mono audio in its second stage. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)
- The disaggregated GLM-Image pipeline runs autoregressive generation and diffusion on separate GPUs, with a router coordinating the intermediate tokens and final image response. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)

## Extracted text segment 5

- Dynamo’s cache-aware multimodal router uses a Rust routing path to distribute image and text requests among vLLM workers on Intel XPU devices. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)
- The disaggregated Intel XPU deployment runs separate prefill and decode worker pools, uses KV-aware routing, and transfers data directly between workers’ device memory. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/v-llm.md)
