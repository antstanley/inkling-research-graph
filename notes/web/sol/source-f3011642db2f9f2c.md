---
type: document
title: "TensorRT-LLM/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md at main · NVIDIA/TensorRT-LLM ·"
resource: https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md
description: Findings from the retrieved public document.
source_sha256: cda52473006017c2a1f3837095b83edf42fc282094697626f2238a4c30764630
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- NVIDIA reports that peak output throughput in its fixed-shape GB300 benchmark rose from 984 to 1,618 tokens per second per GPU. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
- TensorRT LLM uses one attention operator for all three DeepSeek-V4 attention modes, with separate cache pools for sliding-window tokens and compressed history. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)

## Extracted text segment 2

- TensorRT LLM allocates cache pages in raw-token coordinates and scales each compressed buffer's entries per page according to its compression ratio. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
- The source reports that, on B200 with an FP8 KV cache, the optimized FMHA kernel was up to 1.31× faster for CSA prefill and 1.21× faster for HCA generation in the tested shapes. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)

## Extracted text segment 3

- TensorRT LLM bounds the Indexer's temporary logits allocation during long-context prefill by tiling queries, which preserves the exact Top-K result because each row is processed independently. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
- The source reports that peak output throughput for the same DeepSeek-V4 Pro 8K/1K workload rose from 984 to 1,618 tokens per second per GPU between the first validated baseline and the May 28 snapshot. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)

## Extracted text segment 4

- The source reports that peak output throughput for DeepSeek-V4 Pro on GB300 rose from 984 to 1,618 tokens per second per GPU across fixed-shape InferenceX sweeps. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
- AA-AgentPerf replays multi-turn coding sessions to measure how many concurrent agents an inference deployment can support while meeting model-specific service-level thresholds. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)

## Extracted text segment 5

- DeepSeek-V4 routes each request first to a context server and then to an attention data-parallel rank. Full conversation-prefix reuse requires both choices to match where the KV blocks are stored. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
- The study reports that with completed-request backfill, cache-aware routing achieved a cache hit rate comparable to conversation-aware routing and required additional preprocessing and cache tracking. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)

## Extracted text segment 6

- CTX now hashes each block of prompt tokens in a single update, replacing per-token hash updates. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
- The source reports that Artificial Analysis verified GB300 AgentPerf results of 57.5 concurrent requests per GPU at SLO20 and 19.2 at SLO60. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)

## Extracted text segment 7

- The team plans to fuse adjacent GPU operations to reduce intermediate memory traffic and kernel launches. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
- The team is integrating DSpark speculative decoding for DeepSeek-V4 and evaluating it against the MTP baseline. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog26_DeepSeek_V4_on_NVIDIA_Blackwell_Model_Specific_and_Agentic_Workload_Optimizations_in_TensorRT-LLM.md)
