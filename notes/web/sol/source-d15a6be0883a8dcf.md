---
type: document
title: "Nemotron-3-Ultra | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-ultra
description: Findings from the retrieved public document.
source_sha256: 5e0e1d172bc4a8d5f5107acbe818fdd85cb253486f7e6a898e6da4a5949476b3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Nemotron-3-Ultra recipe uses separate manifests to enable a 1M serving context while preserving the model’s native 256K context. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-ultra)
- The recipe reports that all 12 profiles achieved a median time to first token under 5 seconds and median output of at least 50 tokens per second per user on the agentic Moontrace replay. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-ultra)
