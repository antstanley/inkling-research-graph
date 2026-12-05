---
type: document
title: "Dynamo Metrics Collection on Kubernetes"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/observability-k-8-s/metrics.md
description: Findings from the retrieved public document.
source_sha256: 86fe3def169da5d6b1f44fc647ffce72ea0879b3e72ec7649a0005efbf3bb777
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Prometheus Operator uses PodMonitor resources to discover Dynamo pods and scrape their metrics automatically. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/observability-k-8-s/metrics.md)
- Dynamo exports GPU utilization metrics to Prometheus through dcgm-exporter for display in Grafana. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/observability-k-8-s/metrics.md)
