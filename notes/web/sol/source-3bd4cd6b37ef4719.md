---
type: document
title: "Full-Stack Optimizations for Agentic Inference with Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.0.1/blog/agentic-inference.md
description: Findings from the retrieved public document.
source_sha256: 58faf57c33f2d49db8a28c350686251f9762b997ba9359633cad5684f29b1b0b
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo documentation reports that a 42-call Claude Code session read 891,000 tokens from cache and wrote 76,000 tokens to it. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/agentic-inference.md)
- Dynamo's router selects a worker by minimizing the combined cost of missing cached prefix blocks and the worker's current decoding load. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/agentic-inference.md)

## Extracted text segment 2

- The NeMo Agent Toolkit team reported that its custom router cut median time to first token fourfold and increased median tokens per second 1.5-fold compared with Dynamo’s default routing. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/agentic-inference.md)
- The described KV cache design deduplicates blocks by sequence hash in a global registry and lets workers reuse registered blocks from shared storage. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/blog/agentic-inference.md)
