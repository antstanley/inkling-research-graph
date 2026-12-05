---
type: document
title: "Overall Architecture | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/overview
description: Findings from the retrieved public document.
source_sha256: 502b4e19cd8c00610338ebc2e46afe03f80438ff4e25ddd5607c9c1b9da4349c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo separates prompt prefill from token decoding so the two stages can scale independently. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/overview)
- Dynamo routes inference requests to workers using both worker load and overlap with cached KV state. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/overview)
