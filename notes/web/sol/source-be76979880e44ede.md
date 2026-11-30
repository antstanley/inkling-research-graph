---
type: document
title: "SGLang"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang.md
description: Findings from the retrieved public document.
source_sha256: f2ee1e76c95312270bda60bbfffcbcb8ecaa27306b6510b22442927019fd447c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s SGLang integration supports language model inference, embedding models, multimodal vision models, and diffusion generation. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang.md)
- In disaggregated serving, Dynamo separates SGLang’s prefill and decode phases and uses NIXL to transfer the KV cache. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang.md)
