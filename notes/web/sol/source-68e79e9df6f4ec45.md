---
type: document
title: "Intel Xeon performance on R1 671B quants? · ggml-org llama.cpp · Discussion #12088 · GitHub"
resource: https://github.com/ggml-org/llama.cpp/discussions/12088
description: Findings from the retrieved public document.
source_sha256: 7d169e34aaf0a3406b9f459aac42e3af7e768bdc3fb9bfb283adf324ccc457e2
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- The source benchmarks CPU-only llama.cpp inference across several DeepSeek-R1 671B GGUF quantizations on a dual-socket Xeon 6980P server. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)
- With one NUMA node on one CPU socket, the source reports that Q4_K_M generated 10.0 tokens per second in ik_llama.cpp and 7.8 in llama.cpp. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)

## Extracted text segment 2

- The source reports idle sequential memory access latency measured by Intel Memory Latency Checker across six NUMA nodes. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)
- The source reports 38.08 tokens per second for the 512-token prompt processing test with the Q4_K_M model at 86 CPU threads. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)

## Extracted text segment 3

- The source reports 52.54 tokens per second for prompt processing in the single-socket Q8_0 benchmark at 128 CPU threads. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)
- The source reports 2 tokens per second in an RPC experiment designed to keep mixture-of-experts block processing and memory on the same NUMA node. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)

## Extracted text segment 4

- The model-loading log reports that all 62 layers were offloaded to the GPU. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)
- The CPU benchmark reports a mean generation rate of 9.94 tokens per second with 128 threads in the 128-token generation test. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)

## Extracted text segment 5

- The source reports that the 671B Q4_K Medium model processed the 512-token prompt at 143.04 tokens per second on the 128-thread CPU run. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)
- The source reports that the 671B Q8_0 model generated 7.52 tokens per second in the 128-token generation test on the 64-thread CPU run. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)

## Extracted text segment 6

- A participant estimated that the Unsloth Q4_K_M benchmark peaked at about 6.2 tokens per second during generation. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)
- A participant reported that enabling NUMA in KTransformers allowed their test to use all 768 GB of DDR5 memory. [Primary source](https://github.com/ggml-org/llama.cpp/discussions/12088)
