---
type: document
title: "Observability"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/operations/observability.md
description: Findings from the retrieved public document.
source_sha256: feef027f93a8b91221b7665b3137906dc45a3d1a208ff6a1892acfeb553ebb62
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo enables application metrics by default, and its operator creates a PodMonitor and labels managed pods for Prometheus discovery. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/observability.md)
- Dynamo’s opt-in Forward Pass Metrics tracing captures backend scheduler telemetry in rotating gzip-compressed JSONL files. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/observability.md)

## Extracted text segment 2

- The Dynamo documentation gives the worker startup probe about two hours for model downloads and engine warm-up. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/observability.md)
- Kubernetes excludes the Dynamo frontend from Ready Service endpoints while its model-specific readiness probe fails. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/observability.md)
