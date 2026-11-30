---
type: document
title: "Disaggregation and Performance Tuning"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/tuning-disaggregated-performance.md
description: Findings from the retrieved public document.
source_sha256: c373facf2dfb820a8121d79571f6df63ed5a88d6cb2fd0d0a052ecba2a85e3f0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo separates prefill and decoding into different inference engines to reduce interference between the two phases. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/tuning-disaggregated-performance.md)
- The guide reports that increasing tensor parallelism from one to four B200 GPUs raised KV cache capacity per GPU from 113 GB to 144 GB for NVFP4 Llama 3.3 70B in vLLM. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/tuning-disaggregated-performance.md)
