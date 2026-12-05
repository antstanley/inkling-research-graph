---
type: document
title: "Full-Stack Optimizations for Agentic Inference with Dynamo"
resource: https://docs.nvidia.com/dynamo/dev/digest/agentic-inference.md
description: Findings from the retrieved public document.
source_sha256: 06d53f79aa8bb657bb62986f6a26205041a143066e622b3b13b7bcd7ae80a6c5
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo uses a shared internal representation to serve three inference API endpoints from one deployment. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/agentic-inference.md)
- Dynamo’s router selects workers by weighing how much of the request is already cached against each worker’s current decoding load. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/agentic-inference.md)

## Extracted text segment 2

- The source reports that the NeMo Agent Toolkit team's custom router reduced median time to first token by a factor of four compared with Dynamo's default routing. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/agentic-inference.md)
- In the shared cache design, workers can load cached prefix blocks from shared storage to avoid recomputing the same prefix. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/agentic-inference.md)
