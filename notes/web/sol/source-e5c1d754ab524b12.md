---
type: document
title: "KVCache Offloading — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html
description: Findings from the retrieved public document.
source_sha256: 39cdd9282f41903425af43eb010159d8d349bc2314beec22bb8245862c96e3d5
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- AIBrix’s L1 cache stores computed key-value blocks in the engine pod’s host memory and reloads them when a request shares the cached prefix. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)
- AIBrix’s distributed L2 cache lets one engine replica reuse a prefix computed by another. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)

## Extracted text segment 2

- The AIBRIX example sizes the L1 KV cache by dividing the pod memory budget by the tensor parallel size and subtracting the inference engine’s estimated memory use. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)
- The source records an HTTP 200 response from a chat completion request sent through a port-forwarded Envoy Gateway. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)

## Extracted text segment 3

- The source reports that increasing the cache replica count from one to three resulted in three running KV cache pods. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)
- The source states that the documented version supports InfiniStore only over RDMA. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)

## Extracted text segment 4

- The VLLM-OpenAI container plan uses a Dockerfile to install dependencies and copy the model code into the image. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)
- The AIBrix example shows how to view profiling results and flamegraphs for its offloading connectors after generating inference requests. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/kvcache-offloading.html)
