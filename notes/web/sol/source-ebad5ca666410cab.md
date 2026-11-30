---
type: document
title: "Cosmos3 Super Reasoner | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-super-reasoner
description: Findings from the retrieved public document.
source_sha256: 858c4e68d5c2d33c10a590337bd870693ba28c47f36e5efdc3d685a8af3cb000
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Each Cosmos3 Super Reasoner replica maintains a separate multimodal processor cache. Per-video session affinity routes questions about the same video to one worker so it can reuse its cached processing. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-super-reasoner)
- The source reports that in a single-run AIPerf benchmark on eight H200 GPUs, per-video session affinity raised throughput by 22% to 41% across tested concurrency levels and held median time to first token at 44 ms. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-super-reasoner)
