---
type: document
title: "Disaggregation and Performance Tuning"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/tuning-disaggregated-performance.md
description: Findings from the retrieved public document.
source_sha256: f98292838a2370ba178c20058e36b796cf950e19bbd377c869f0993c7e299237
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo disaggregation runs prefill and decode in separate inference engines to reduce interference between the two stages. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/tuning-disaggregated-performance.md)
- The Dynamo guide says that increasing the decode batch size and token limit enlarges intermediate tensors, leaving less memory for the KV cache. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/tuning-disaggregated-performance.md)
