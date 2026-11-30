---
type: document
title: "LoRA Adapters"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/lo-ra-adapters.md
description: Findings from the retrieved public document.
source_sha256: 081e8f2da0a722d4ff9bacc471fb017596d17152f961697752972752e2ece6da
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo workers can load and unload LoRA adapters at runtime without restarting. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/lo-ra-adapters.md)
- When KV-aware routing is enabled, Dynamo includes the LoRA adapter identity in cache block hashes so requests using the same adapter can reuse cached prefixes. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/lo-ra-adapters.md)
