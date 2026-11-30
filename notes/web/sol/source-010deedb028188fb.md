---
type: document
title: "Dynamo Metrics"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/user-guides/observability-local/metrics.md
description: Findings from the retrieved public document.
source_sha256: 7bf5b5be561b26d58341ba796262482189254e6b417eb2a3dc9ebc2c5ee3f142
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes metrics over HTTP at /metrics using the Prometheus text exposition format. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/user-guides/observability-local/metrics.md)
- Dynamo's frontend counts a request as queued from the start of HTTP handling until first-token generation begins, including prefill. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/user-guides/observability-local/metrics.md)
