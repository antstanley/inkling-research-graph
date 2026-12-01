---
type: document
title: "LoRA Adapters"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/lo-ra-adapters.md
description: Findings from the retrieved public document.
source_sha256: feac3bc2666de3274430bcb71bdd7d1f2645bdd1eb60c87d902adee6be730bca
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo workers can load and unload LoRA adapters at runtime without a restart. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/lo-ra-adapters.md)
- Dynamo's KV-aware router includes the LoRA adapter identity in block hashes, so identical token sequences can be cached separately for different adapters. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/lo-ra-adapters.md)
