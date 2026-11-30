---
type: document
title: "Model Configuration — NVIDIA Triton Inference Server"
resource: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html
description: Findings from the retrieved public document.
source_sha256: 1a6d46dc8a59cf8fe211900de1088c3a91a1fc1ae8a2c12a203f7bb50ecfd06e
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Triton’s decoupled transaction policy lets a model return a different number of responses than requests and deliver responses out of request order. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html)
- Triton can batch requests dynamically or by sequence when all model inputs and outputs share a leading batch dimension. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html)

## Extracted text segment 2

- Triton uses ModelTensorReshape to reconcile differences between inference API tensor shapes and the shapes a model framework or custom backend expects or produces. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html)
- Triton’s Latest version policy selects model versions by descending numeric version number. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html)

## Extracted text segment 3

- Triton reports a model configured with ModelWarmup as ready for inference only after warmup completes. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html)
- Triton response caching requires enabling it in the model configuration and supplying the cache configuration option at server startup. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html)
