---
type: document
title: "Engine Arguments - vLLM"
resource: https://docs.vllm.ai/en/latest/configuration/engine_args/
description: Findings from the retrieved public document.
source_sha256: 0c23b3839b7a0579b0147907791487154508aa3e6394850e532caa4755709809
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- vLLM uses engine arguments to configure both offline inference through the LLM class and online serving through the vllm serve command. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- In automatic mode, vLLM uses the model's full context length if it fits in GPU memory and selects the largest length that fits otherwise. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)

## Extracted text segment 2

- The asynchronous renderer uses a thread pool to process tokenization, chat templates, and multimodal inputs across concurrent requests. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- The default safetensors loading strategy uses memory mapping and automatically prefetches NFS checkpoints when their total size fits within 90% of available RAM. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)

## Extracted text segment 3

- The vLLM documentation says the all-to-all backend reduces NCCL calls from three to two per layer for MLA models. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- Replicating the MLA query projection lets each rank skip the query all-gather during decoding by computing the projection locally. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)

## Extracted text segment 4

- Extensible KV caching reserves a range of device virtual addresses and commits physical pages after warmup, sizing the cache from memory available after CUDA graph capture. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- The prefix match unit can enable cache hits inside a physical block when it evenly divides the block size of every KV cache group. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)

## Extracted text segment 5

- The multimodal processor cache lets vLLM reuse previously processed inputs and skip repeated preprocessing. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- The multimodal preprocessor and mapper support a shared-memory FIFO cache and a mirrored LRU cache. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)

## Extracted text segment 6

- vLLM's detailed iteration logs include request and token counts, plus elapsed GPU time when the output worker measures it using CUDA events. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- The vLLM API server enforces the configured in-flight request limit across all data-parallel ranks it routes to and returns HTTP 503 for new requests when the limit is reached. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)

## Extracted text segment 7

- Inductor can reuse a graph compiled for a general shape across multiple input sizes. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- FlashInfer autotuning benchmarks kernel implementations during warmup and selects the fastest one measured. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)

## Extracted text segment 8

- vLLM’s Engram configuration controls how N-gram embeddings are stored and sharded. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
- vLLM documents O2 as the default optimization level and describes the levels as a trade-off between startup time and runtime performance. [Primary source](https://docs.vllm.ai/en/latest/configuration/engine_args/)
