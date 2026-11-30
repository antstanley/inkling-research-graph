---
type: document
title: "Optimization — NVIDIA Triton Inference Server"
resource: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/optimization.html
description: Findings from the retrieved public document.
source_sha256: 96ee53465e78c2eb4191d2c9287867c788c0b3b0b2290f3995738f7a9bfb56f1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Triton’s dynamic batcher groups individual inference requests so the model can process them together. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/optimization.html)
- At two concurrent requests, the source reports that TensorRT optimization for ONNX DenseNet raised throughput from 138.2 to 273.8 inferences per second and reduced client p95 batch latency from 14,548 to 7,347 microseconds. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/optimization.html)
