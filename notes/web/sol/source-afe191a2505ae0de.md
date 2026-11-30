---
type: document
title: "Qwen3-32B FP8"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b-fp8.md
description: Findings from the retrieved public document.
source_sha256: 50c96c9d90ac67338611a31c4b50ffe3e106c50f4d2b113c9c61d90b463e06c2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo recipe documents three validated Qwen3-32B FP8 deployments: a two-GPU TensorRT-LLM setup and two eight-GPU setups that separate prefill from decode. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b-fp8.md)
- The disaggregated vLLM setup uses NixlConnector to transfer KV cache data and requires all prefill and decode workers to run on the same node. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b-fp8.md)
