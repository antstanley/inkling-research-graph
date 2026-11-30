---
type: document
title: "SGLang"
resource: https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang.md
description: Findings from the retrieved public document.
source_sha256: 6ee92559234d4c77c6ac23ed317a55a282b4e48c4a42a08113ab564c503b5186
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's SGLang backend can run prefill and decoding separately and transfer the key-value cache between them using NIXL. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang.md)
- Dynamo's SGLang backend supports full request cancellation in aggregated deployments and limits cancellation to decoding in disaggregated deployments. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang.md)
