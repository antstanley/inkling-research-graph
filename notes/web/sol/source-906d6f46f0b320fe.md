---
type: document
title: "LoRA Adapters"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/lo-ra-adapters.md
description: Findings from the retrieved public document.
source_sha256: 9ddefb70a72e22e425f37c7a44d925ce6363039725cdcca22273b7f980c110a6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo workers can load and unload LoRA adapters at runtime without restarting. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/lo-ra-adapters.md)
- With KV-aware routing enabled, Dynamo incorporates the LoRA adapter identity into block hashes so identical token sequences from different adapters occupy separate cache entries. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/lo-ra-adapters.md)
