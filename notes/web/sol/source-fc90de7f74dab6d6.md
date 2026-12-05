---
type: document
title: "Qwen3.6-35B-A3B | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-6-35b-a3b
description: Findings from the retrieved public document.
source_sha256: 0dc9067fd43b8af0b636e9e5fe6b8927dc506db3707389e1684c57f39ac08084
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo recipes use NVFP4 weights with an FP8 KV cache on B200 and GB200, and FP8 weights with a BF16 KV cache on H200. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-6-35b-a3b)
- The source reports that the H200 FP8 benchmark completed 3,410 requests, recorded 131 failures, and delivered 1,332.03 output tokens per second on one GPU. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-6-35b-a3b)
