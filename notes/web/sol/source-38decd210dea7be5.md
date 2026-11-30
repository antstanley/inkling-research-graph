---
type: document
title: "Qwen3-235B-A22B FP8 | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-235b-a22b-fp8
description: Findings from the retrieved public document.
source_sha256: 4c7a8c123d335cbe26031ed4eba175d4f9ee75617ec76440c73a4384a7faf010
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The recipe covers aggregated and disaggregated TensorRT-LLM serving for Qwen3-235B-A22B-FP8 on 16 Hopper or Blackwell GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-235b-a22b-fp8)
- The recipe enables chunked prefill for aggregated deployments and disables it for deployments that separate prefill and decode. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-235b-a22b-fp8)
