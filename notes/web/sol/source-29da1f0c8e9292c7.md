---
type: document
title: "Introducing New KV Cache Reuse Optimizations in NVIDIA TensorRT-LLM | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/introducing-new-kv-cache-reuse-optimizations-in-nvidia-tensorrt-llm?ncid=so-twit-363876&linkId=100000330323229
description: Findings from the retrieved public document.
source_sha256: ea64217a9052e9eedf179a81cd2f34dfe0665e2ae979ea7c5259b63eb114917b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA reports that priority-based eviction increased the KV cache hit rate by around 20% in internal benchmarks, with gains varying by workload. [Primary source](https://developer.nvidia.com/blog/introducing-new-kv-cache-reuse-optimizations-in-nvidia-tensorrt-llm?ncid=so-twit-363876&linkId=100000330323229)
- The TensorRT-LLM KV cache event API reports when blocks are stored, removed, or updated, allowing applications to use cache state across executors for request routing and scheduling. [Primary source](https://developer.nvidia.com/blog/introducing-new-kv-cache-reuse-optimizations-in-nvidia-tensorrt-llm?ncid=so-twit-363876&linkId=100000330323229)
