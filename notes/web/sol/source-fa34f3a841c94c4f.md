---
type: document
title: "Gemma-4-31B | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/gemma-4-31b
description: Findings from the retrieved public document.
source_sha256: 4744f865c70a8ddc224a3880bc50e4ebaa565e2140fc3060ee84633117292b91
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- All three Gemma-4-31B deployment targets use KV-aware routing and offload the KV cache to the CPU. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/gemma-4-31b)
- The source reports that the AIPerf benchmark replays 3,541 requests with a median input length of 64K tokens, a median output length of 400 tokens, and about 90% KV-cache reuse. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/gemma-4-31b)
