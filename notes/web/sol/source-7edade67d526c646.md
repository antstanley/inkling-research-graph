---
type: document
title: "Qwen3-32B FP8 | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b-fp8
description: Findings from the retrieved public document.
source_sha256: 374ac1610df89a04f4658733708f23e118cd3706151a29617831be2ab6e9967a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The recipe documents Dynamo serving for Qwen3-32B-FP8 with TensorRT-LLM or vLLM in aggregated and disaggregated configurations. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b-fp8)
- The aggregated TensorRT-LLM configuration uses CUDA graphs for inference and stores the KV cache in FP8 to reduce memory use. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b-fp8)
