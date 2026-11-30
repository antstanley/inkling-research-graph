---
type: document
title: "Optimizing Inference on Large Language Models with NVIDIA TensorRT-LLM, Now Publicly Available | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/optimizing-inference-on-llms-with-tensorrt-llm-now-publicly-available
description: Findings from the retrieved public document.
source_sha256: fe609748240c113e79314d5a8f86e2e4002da7e44aa1d8740a1bfb55b67498b0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- TensorRT-LLM is an open-source library designed to accelerate inference for large language models on NVIDIA GPUs. [Primary source](https://developer.nvidia.com/blog/optimizing-inference-on-llms-with-tensorrt-llm-now-publicly-available)
- NVIDIA explains that the TensorRT compiler can fuse multiple operations into one GPU kernel to reduce memory movement and kernel launch overhead. [Primary source](https://developer.nvidia.com/blog/optimizing-inference-on-llms-with-tensorrt-llm-now-publicly-available)

## Extracted text segment 2

- The world_size setting specifies how many GPUs the model was built to use. [Primary source](https://developer.nvidia.com/blog/optimizing-inference-on-llms-with-tensorrt-llm-now-publicly-available)
- The running Triton Inference Server accepts inference requests through its client libraries or via HTTP at the generate endpoint. [Primary source](https://developer.nvidia.com/blog/optimizing-inference-on-llms-with-tensorrt-llm-now-publicly-available)
