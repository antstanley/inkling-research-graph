---
type: document
title: "Examples"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/examples.md
description: Findings from the retrieved public document.
source_sha256: d1abd293da5add75576bd31b0bf4b311abb4cdb4191b806c07fe2af265db8202
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In Dynamo's aggregated SGLang deployment, one worker performs both prefill and decoding. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/examples.md)
- Dynamo's disaggregated SGLang deployment runs prefill and decoding on separate workers and uses NIXL to transfer the KV cache between them. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/examples.md)
