---
type: document
title: "Qwen3-32B | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b
description: Findings from the retrieved public document.
source_sha256: f278d9d7749f84323d910c58cc5b591735a24071f5562c2387db7536856cf8cb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The recipe serves Qwen3-32B with Dynamo and vLLM on 16 H200 GPUs, separating prefill from decode and using KV-aware routing to take advantage of shared prefixes in multi-turn conversations. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b)
- The source reports that the benchmark replays 12,031 Mooncake conversation requests on a fixed schedule to measure latency at the request rate set by the trace. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b)
