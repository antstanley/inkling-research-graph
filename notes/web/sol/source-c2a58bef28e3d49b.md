---
type: document
title: "Auto Deploy with DGDR | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough
description: Findings from the retrieved public document.
source_sha256: d8416cc4a052201bcdc8e63cde5f01895d54a2d4da061e38264c5a45eddfe5c7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo uses the requested model, backend, workload, and optional latency targets to select a configuration and generate a DynamoGraphDeployment after profiling the cluster’s GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough)
- The guide says rapid profiling simulates inference performance in about 30 seconds, while thorough profiling benchmarks candidate configurations on GPUs and takes two to four hours. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough)

## Extracted text segment 2

- With autoApply disabled, the DGDR stops in Ready and stores the generated deployment configuration for review. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough)
- The operator keeps each profiling Job in the same Kubernetes namespace as its DGDR. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough)
