---
type: document
title: "Disaggregation"
resource: https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/disaggregation.md
description: Findings from the retrieved public document.
source_sha256: 2df76e3b4fe63453df6f98818ffeb63081d285e286304cb4c53bddc3306df520
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Disaggregated LLM serving assigns prefill and decoding to separate workers so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/disaggregation.md)
- The prefill worker uses RDMA to write the KV cache directly into the decode worker's GPU memory. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/sg-lang/disaggregation.md)
