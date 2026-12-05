---
type: document
title: "Disaggregation and Performance Tuning"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/user-guides/tuning-disaggregated-performance.md
description: Findings from the retrieved public document.
source_sha256: 2828b3b7bc327c5f2ac307a215d2f0e6bac64540a9252dbf34b9dec1b6fea24e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo separates prefill and decoding into different engines to reduce interference between the two inference phases. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/user-guides/tuning-disaggregated-performance.md)
- For Llama 3.3 70B with NVFP4 on B200 GPUs using vLLM, the guide reports that KV cache per GPU rose from 113 GB at tensor parallelism size 1 to 144 GB at size 4. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/user-guides/tuning-disaggregated-performance.md)
