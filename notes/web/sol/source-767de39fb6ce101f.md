---
type: document
title: "Qwen3-235B-A22B FP8"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-235b-a22b-fp8.md
description: Findings from the retrieved public document.
source_sha256: b31d9f4c0e305c97b103b51180f4f4bca72f38c61aa4bb57b32e97dbbf830264
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide describes four TensorRT-LLM configurations for serving Qwen3-235B-A22B-FP8, each using 16 GPUs and KV-aware routing. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-235b-a22b-fp8.md)
- The benchmark uses 4K input tokens, 200 output tokens, and concurrency 32 to compare aggregated and disaggregated serving on the same GPU architecture. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-235b-a22b-fp8.md)
