---
type: document
title: "Disaggregation"
resource: https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/disaggregation.md
description: Findings from the retrieved public document.
source_sha256: e806de55bbd611b99cc0434bdfc5a6c38c7504502374e99b6207b8b24ffde70c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Disaggregated LLM serving assigns prefill and decode to separate workers so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/disaggregation.md)
- The prefill worker uses RDMA to write the KV cache directly into the decode worker's GPU memory while the decode worker checks for completion. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/backends/sg-lang/disaggregation.md)
