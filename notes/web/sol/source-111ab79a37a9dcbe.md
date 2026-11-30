---
type: document
title: "vLLM"
resource: https://docs.nvidia.com/dynamo/v1.0.0/backends/v-llm.md
description: Findings from the retrieved public document.
source_sha256: 7a7e920a68bf21c732cfacda40ddbb566c4cd555198c50e10d17c2d1790c57d1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo integrates vLLM engines into its distributed runtime, adds request cancellation, and retains compatibility with native vLLM engine arguments. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/v-llm.md)
- Dynamo's disaggregated vLLM serving separates prefill from decoding and uses NIXL to transfer key-value cache data. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/backends/v-llm.md)
