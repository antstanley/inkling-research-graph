---
type: document
title: "v1.4.2"
resource: https://docs.nvidia.com/dynamo/v1.4.2/llms.txt
description: Findings from the retrieved public document.
source_sha256: 19b179a9244031f6bb00c9dcc7ff8fe1132bf17dcb4961aee9900b73d0cf08ef
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo can run prefill and decoding in separate worker pools for disaggregated serving on Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)
- DynoSim can evaluate a simulated Dynamo configuration by replaying a synthetic workload or a saved trace. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)

## Extracted text segment 2

- Dynamo routes requests to workers based on how much of the request is already represented in their KV caches. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)
- Dynamo caches vision encoder embeddings so it can reuse them when the same multimodal content appears again. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)

## Extracted text segment 3

- Dynamo preserves token state during worker failures and reissues in-flight requests on healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)
- Dynamo's Planner uses engine performance models and traffic forecasts to scale prefill and decode replicas toward latency targets. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)

## Extracted text segment 4

- In Dynamo, SGLang assigns prefill and decoding to different workers and transfers the KV cache between them using RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)
- vLLM-Omni assigns each pipeline stage its own GPU so stages can scale independently and remain isolated. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)

## Extracted text segment 5

- DynoSim uses discrete-event simulation to map serving trade-offs before validating them on a real cluster. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)
- NVIDIA Dynamo Snapshot combines CUDA and host checkpoints to restore warm inference workers on Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/v1.4.2/llms.txt)
