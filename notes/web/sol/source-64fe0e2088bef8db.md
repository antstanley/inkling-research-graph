---
type: document
title: "Operator Metrics"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/observability-k-8-s/operator-metrics.md
description: Findings from the retrieved public document.
source_sha256: fc9f53aa721282d8d4e16838e38e100edc4b9477b1aa99abc75237a2040c504d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo Operator exposes Prometheus metrics to monitor its own health and performance separately from frontend and worker metrics. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/observability-k-8-s/operator-metrics.md)
- Prometheus collects Dynamo Operator metrics through a ServiceMonitor that the Helm chart creates by default. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/observability-k-8-s/operator-metrics.md)
