---
type: document
title: "Restore Workers with Dynamo Snapshot"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/dynamo-snapshot-experimental.md
description: Findings from the retrieved public document.
source_sha256: 8ed64ffb1f33805115fa15282e377527db5b4a92ab3ea818c49aa2a96f0c7b31
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- NVIDIA Dynamo Snapshot restores initialized workers so new replicas can skip model initialization. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/dynamo-snapshot-experimental.md)
- The multi-GPU TensorRT-LLM example uses both tensor and expert parallelism across eight GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/dynamo-snapshot-experimental.md)

## Extracted text segment 2

- The container must launch a Python module directly and supply a nonempty module name. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/dynamo-snapshot-experimental.md)
- Admission can accept a module that lacks the restore standby hook. The module receives the restore environment and startup probe, then runs its normal workload. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/dynamo-snapshot-experimental.md)
