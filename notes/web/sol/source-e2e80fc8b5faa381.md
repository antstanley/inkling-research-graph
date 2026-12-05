---
type: document
title: "Encoder Disaggregation"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/encoder-disaggregation.md
description: Findings from the retrieved public document.
source_sha256: 08567bd10c7d46f1696fc6c8f2eede4f0b6fc4ab853942b1be7baa43665c7a09
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Encoder disaggregation runs the vision encoder in a dedicated worker that sends embeddings to downstream workers via NIXL. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/encoder-disaggregation.md)
- In the E/P/D pattern, separate workers handle encoding, prefill, and decoding. The prefill worker passes its KV cache to the decode worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/encoder-disaggregation.md)
