---
type: document
title: "LoRA Adapters"
resource: https://docs.nvidia.com/dynamo/dev/cli/operations/lo-ra-adapters.md
description: Findings from the retrieved public document.
source_sha256: 2b62733e7781cbda0099a9a586d96a98624390e322726925e674c23d831a6c93
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LoRA adapters let Dynamo serve specialized model variants that share the same base weights. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/lo-ra-adapters.md)
- Dynamo can load and unload LoRA adapters while workers keep running. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/lo-ra-adapters.md)

## Extracted text segment 2

- The documentation identifies vLLM as the validated backend for KV-aware LoRA routing and describes SGLang support for that routing as experimental. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/lo-ra-adapters.md)
- The router includes LoRA adapter identity in KV block hashes so requests using the same adapter can reuse cached prefixes while identical tokens under different adapters remain separate. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/operations/lo-ra-adapters.md)
