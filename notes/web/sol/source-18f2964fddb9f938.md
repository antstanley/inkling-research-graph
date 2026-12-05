---
type: document
title: "Benchmark and Profiling - SGLang Documentation"
resource: https://docs.sglang.io/docs/developer_guide/benchmark_and_profiling
description: Findings from the retrieved public document.
source_sha256: 75c2fdcc95d7f0533b92e1b32a412fffe7ab62c42c174adf34191fd5dc31b792
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- SGLang’s bench_serving tool measures throughput and token latency by sending asynchronous HTTP requests to a running server at controlled rates. [Primary source](https://docs.sglang.io/docs/developer_guide/benchmark_and_profiling)
- SGLang’s bench_one_batch tool profiles individual kernels by running prefill and decode separately on a fixed batch. [Primary source](https://docs.sglang.io/docs/developer_guide/benchmark_and_profiling)

## Extracted text segment 2

- During profiling, SGLang can add per-step query and KV token aggregates to GPU stream markers for compute and memory bound analysis. [Primary source](https://docs.sglang.io/docs/developer_guide/benchmark_and_profiling)
- SGLang supports automatic trace merging across multiple forms of parallelism. For multi-node runs, merging requires a shared output directory accessible to every node. [Primary source](https://docs.sglang.io/docs/developer_guide/benchmark_and_profiling)

## Extracted text segment 3

- SGLang can automatically add NVTX markers to each model layer for per-layer profiling in Nsight Systems. [Primary source](https://docs.sglang.io/docs/developer_guide/benchmark_and_profiling)
- SGLang can benchmark a model with dummy weights using only its configuration file. [Primary source](https://docs.sglang.io/docs/developer_guide/benchmark_and_profiling)
