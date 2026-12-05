---
type: document
title: "3x Faster AllReduce with NVSwitch and TensorRT-LLM MultiShot | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/3x-faster-allreduce-with-nvswitch-and-tensorrt-llm-multishot
description: Findings from the retrieved public document.
source_sha256: aa118df91f5b1ee507738ddc6f72918045c7cef19a4171904b6cde8a5fa1cc86
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- TensorRT-LLM MultiShot performs AllReduce in two communication steps regardless of GPU count. It uses ReduceScatter followed by AllGather via NVSwitch multicast. [Primary source](https://developer.nvidia.com/blog/3x-faster-allreduce-with-nvswitch-and-tensorrt-llm-multishot)
- NVIDIA reports that MultiShot can be nearly three times as fast as Ring AllReduce, with the gains most apparent at smaller message sizes and high parallelism. [Primary source](https://developer.nvidia.com/blog/3x-faster-allreduce-with-nvswitch-and-tensorrt-llm-multishot)
