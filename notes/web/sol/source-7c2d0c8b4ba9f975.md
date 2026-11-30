---
type: document
title: "Cosmos3 Nano Reasoner"
resource: https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-nano-reasoner.md
description: Findings from the retrieved public document.
source_sha256: 26f63e6fbe90b61673c4f324064459036d153d2c3f1408321d901e7043299fc2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Per-video session affinity routes questions about the same video to one worker, which reuses its cached video processing across questions. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-nano-reasoner.md)
- In a single-run benchmark on eight H200 GPUs, the source reports that median request latency at concurrency 16 fell from 583 ms with round robin to 349 ms with session affinity. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-nano-reasoner.md)
