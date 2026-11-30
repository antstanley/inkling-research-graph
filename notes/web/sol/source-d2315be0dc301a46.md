---
type: document
title: "Full-Stack Optimizations for Agentic Inference with Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.0.2/blog/agentic-inference.md
description: Findings from the retrieved public document.
source_sha256: f7d2e81f744489d4121019d26ad318d00241167ce9410b3eac585411df7ecad7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo serves three agent-facing API endpoints through a shared internal representation, allowing one deployment to support harnesses that use different endpoints. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/blog/agentic-inference.md)
- Dynamo’s router uses a global index of KV cache blocks to estimate prefix overlap on each worker and weighs cache misses against current decoding load when selecting a worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/blog/agentic-inference.md)

## Extracted text segment 2

- The NeMo Agent Toolkit team reports that its custom router cut median time to first token fourfold compared with Dynamo's default routing. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/blog/agentic-inference.md)
- Shared KV storage lets workers reuse cached prefixes computed by other workers, reducing redundant prefill computation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/blog/agentic-inference.md)
