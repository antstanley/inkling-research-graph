---
type: document
title: "Full-Stack Optimizations for Agentic Inference with Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.1.0/blog/agentic-inference.md
description: Findings from the retrieved public document.
source_sha256: 12fd537b3d4d2cad28de5fed73eb2bd5fcf025810eed849ed96eb583a277ffea
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s router indexes KV cache blocks by worker and selects a worker by weighing the cost of cache misses against its current decode load. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/agentic-inference.md)
- The source reports that a 42-call Claude Code session read 891,000 tokens from cache and wrote 76,000 tokens to cache, a ratio of 11.7 to 1. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/agentic-inference.md)

## Extracted text segment 2

- The source reports that NeMo Agent Toolkit's online-learning router cut median time to first token by a factor of four and increased median token throughput by a factor of 1.5 compared with Dynamo's default router. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/agentic-inference.md)
- In the shared KV cache design, a global registry deduplicates blocks by sequence hash. Registered blocks are immutable and accessible to workers that can reach their storage tier. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/agentic-inference.md)
