---
type: document
title: "Disaggregation"
resource: https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/disaggregation.md
description: Findings from the retrieved public document.
source_sha256: f34acb5d58d2d0af4fe602e0c29b04980952626ec3feeb97b5fcceaebf92e1ba
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Disaggregated LLM serving assigns prefill and decoding to separate workers so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/disaggregation.md)
- The prefill worker writes the KV cache directly into the decode worker's GPU memory using RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/backends/sg-lang/disaggregation.md)
