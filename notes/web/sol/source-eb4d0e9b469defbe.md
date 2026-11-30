---
type: document
title: "Profiler Guide"
resource: https://docs.nvidia.com/dynamo/v1.0.0/components/profiler/profiler-guide.md
description: Findings from the retrieved public document.
source_sha256: 9964caca6aad81cd3c219624db7e923e7ed87a1b1a95c9f9fd15ee1ffd360309
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo Profiler uses the model, hardware, and SLA targets to select prefill and decode configurations and generate deployment YAML. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/profiler/profiler-guide.md)
- In thorough mode, the profiler deploys each candidate parallelization configuration as a Kubernetes workload and measures its performance with AIPerf. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/profiler/profiler-guide.md)

## Extracted text segment 2

- AIPerf profiles models by measuring performance on test deployments in Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/profiler/profiler-guide.md)
- The profiler generates interpolation data that informs the SLA Planner’s autoscaling decisions. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/components/profiler/profiler-guide.md)
