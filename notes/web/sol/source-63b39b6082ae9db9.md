---
type: document
title: "Dynamic Batching & Concurrent Model Execution — NVIDIA Triton Inference Server"
resource: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tutorials/Conceptual_Guide/Part_2-improving_resource_utilization/README.html
description: Findings from the retrieved public document.
source_sha256: 7eccc2a4d713115e13002125f8006a3a72934bf2196311ba49bab22f75222235
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Triton dynamic batching groups incoming inference requests into a single batch to improve throughput. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tutorials/Conceptual_Guide/Part_2-improving_resource_utilization/README.html)
- At 16 concurrent requests, the source reports that the text recognition benchmark with dynamic batching reached 3,187.76 inferences per second at 10.567 ms client p95 batch latency. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tutorials/Conceptual_Guide/Part_2-improving_resource_utilization/README.html)

## Extracted text segment 2

- The text recognition benchmark reports that throughput rose from 1446.26 to 4134.09 inferences per second as concurrency increased from 2 to 16, while client p95 batch latency rose from 3108 to 8244 microseconds. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tutorials/Conceptual_Guide/Part_2-improving_resource_utilization/README.html)
- The tutorial describes dynamic batching and concurrent model execution as ways to improve resource utilization. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tutorials/Conceptual_Guide/Part_2-improving_resource_utilization/README.html)
