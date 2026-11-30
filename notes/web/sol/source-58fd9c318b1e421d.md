---
type: document
title: "SGLang | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview
description: Findings from the retrieved public document.
source_sha256: 152da79a82643e677e9569d1fa6c3c200b0653addcdbf575d4cc870493740665
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s SGLang backend separates prefill and decoding and uses NIXL to transfer the KV cache between them. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview)
- In the experimental sidecar configuration, the Dynamo worker runs outside SGLang and communicates with its Rust server over gRPC. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview)
