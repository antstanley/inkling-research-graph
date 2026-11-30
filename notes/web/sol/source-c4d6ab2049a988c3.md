---
type: document
title: "Disaggregation"
resource: https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/disaggregation.md
description: Findings from the retrieved public document.
source_sha256: b15ded7aafd9ae6f2ed368d2cfbbda95f14c9a6a36973078328da93e1b3e30e6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Disaggregated LLM serving runs prefill and decode on separate workers so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/disaggregation.md)
- The prefill worker uses RDMA to write the KV cache directly into the decode worker's GPU memory. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/backends/sg-lang/disaggregation.md)
