---
type: document
title: "Sweeper Architecture"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/simulation/ai-simulate/sweeper/architecture.md
description: Findings from the retrieved public document.
source_sha256: 924a9ef44d29a866ce6ac7617994bde374837050138c6a45aec9db8ece85ea9f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Each worker creates a single runner and uses it across multiple candidate replays. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/simulation/ai-simulate/sweeper/architecture.md)
- The optimizer uses a cache scoped to the current sweep run when it repeats an identical suggestion. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/simulation/ai-simulate/sweeper/architecture.md)
