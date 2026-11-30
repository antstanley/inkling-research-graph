---
type: document
title: "Values allow PodMonitors to be picked up that are outside of the kube-prometheus-stack helm release"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/observability-k-8-s/metrics.md
description: Findings from the retrieved public document.
source_sha256: 9e4923d3e63ddb612a423dc007dbe6fb2cf2f9a49d58929767a2b33ec451961e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo operator automatically creates a PodMonitor so the Prometheus Operator can discover and scrape metrics from Dynamo pods. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/observability-k-8-s/metrics.md)
- The Dynamo Grafana dashboard tracks time to first token, inter-token latency, and total request duration. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/kubernetes-deployment/observability-k-8-s/metrics.md)
