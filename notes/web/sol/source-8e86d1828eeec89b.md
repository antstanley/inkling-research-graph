---
type: document
title: "Profile with Nsight Operator"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/operations/nsight-operator-profiling.md
description: Findings from the retrieved public document.
source_sha256: 8b50d45ac4edfc7c574cd5ce0a53e45084c93ad05a29c3ed1dc383b2630eab82
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Each profiled pod uploads a separate report for each profiled process to S3 or to Nsight's in-cluster storage. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/nsight-operator-profiling.md)
- Nsight Operator can profile selected Dynamo components over the same capture window when their profiling rules share a tag. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/nsight-operator-profiling.md)

## Extracted text segment 2

- The Nsight coordinator starts and stops the profiling window independently of the CLI connection. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/nsight-operator-profiling.md)
- The source reports that end-to-end latency rose by about 18% during a 30-second profiling window with node-level CUDA graph tracing on one vLLM worker. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/nsight-operator-profiling.md)
