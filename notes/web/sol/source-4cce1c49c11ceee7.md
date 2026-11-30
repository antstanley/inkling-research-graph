---
type: document
title: "Encoder Disaggregation"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/multimodal/encoder-disaggregation.md
description: Findings from the retrieved public document.
source_sha256: 7e05407bac94c538742720b942c0c5152dce22d5afdb8c5fda776078c2e4a7b0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Encoder disaggregation gives vision encoding its own worker, which sends embeddings to downstream workers over NIXL using RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/multimodal/encoder-disaggregation.md)
- In the fully disaggregated pattern, the encoder sends embeddings to the prefill worker, which passes the KV cache to a separate decode worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/multimodal/encoder-disaggregation.md)
