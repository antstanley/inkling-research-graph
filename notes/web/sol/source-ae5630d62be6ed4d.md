---
type: document
title: "Cosmos3 Super Reasoner"
resource: https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-super-reasoner.md
description: Findings from the retrieved public document.
source_sha256: 7b13c39d450f08d185aea706cb5d58ab4c4eb70aca955b746bb2f2f6a68bfbab
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Per-video session affinity routes follow-up questions to the same Cosmos3 worker, which reuses its cached video processing. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-super-reasoner.md)
- At concurrency 16, the source reports 2,276 output tokens per second with session affinity versus 1,619 with round robin. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cosmos3-super-reasoner.md)
