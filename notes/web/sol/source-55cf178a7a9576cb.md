---
type: document
title: "Heterogeneous GPU Inference — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/model-serving/heterogeneous-gpu.html
description: Findings from the retrieved public document.
source_sha256: 5bfc49efc2be13059b7babff16b062844b6ed085a89a34c9c0ce223e68b0742c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The gateway estimates each replica’s serving capacity by counting completed output tokens and smoothing the resulting throughput rate. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/heterogeneous-gpu.html)
- The source reports that after capacity-aware routing was rolled out, average utilization fell from 58.4% to 52.7% on the slower GPU and rose from 24.3% to 53.6% on the faster GPU. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/heterogeneous-gpu.html)

## Extracted text segment 2

- The AIBRIX GPU Optimizer continuously adjusts GPU allocation for each model in response to workload patterns. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/heterogeneous-gpu.html)
- The source reports that SLO-aware routing met the latency objective of 50 milliseconds per token at the 99th percentile in a mixed-workload test using NVIDIA A10 and L20 GPUs. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/heterogeneous-gpu.html)
