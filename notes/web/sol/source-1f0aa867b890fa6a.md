---
type: document
title: "Fast and Scalable AI Model Deployment with NVIDIA Triton Inference Server | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/fast-and-scalable-ai-model-deployment-with-nvidia-triton-inference-server
description: Findings from the retrieved public document.
source_sha256: c058b3a0897ab77930e01213d6061b3a4e73dfd379a60af70025e6918ccda3e8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Triton’s dynamic batching combines independent inference requests on the server and can use a latency target to balance throughput and response time. [Primary source](https://developer.nvidia.com/blog/fast-and-scalable-ai-model-deployment-with-nvidia-triton-inference-server)
- Triton uses pipeline parallelism to distribute groups of layers across GPUs and tensor parallelism to split individual layers across GPUs. [Primary source](https://developer.nvidia.com/blog/fast-and-scalable-ai-model-deployment-with-nvidia-triton-inference-server)

## Extracted text segment 2

- Amazon SageMaker integrates NVIDIA Triton Inference Server to serve machine learning models with dynamic batching and support for multiple frameworks. [Primary source](https://developer.nvidia.com/blog/fast-and-scalable-ai-model-deployment-with-nvidia-triton-inference-server)
- According to the source, Siemens Energy uses computer vision models served by Triton to detect leaks and other abnormalities in power plants. [Primary source](https://developer.nvidia.com/blog/fast-and-scalable-ai-model-deployment-with-nvidia-triton-inference-server)
