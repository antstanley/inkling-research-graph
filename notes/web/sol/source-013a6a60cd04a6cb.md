---
type: document
title: "Disaggregation"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/disaggregation.md
description: Findings from the retrieved public document.
source_sha256: 6faa410c3a3af28d05cc1fb3123dd1e6cf452b6d5c536509c2f3ebfbbfa72520
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Disaggregated LLM serving assigns prefill and decoding to separate workers so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/disaggregation.md)
- The prefill worker writes the KV cache directly into the decode worker's GPU memory using RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/sg-lang/disaggregation.md)
