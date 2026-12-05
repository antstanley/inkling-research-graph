---
type: document
title: "Dynamo Logging"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/logging.md
description: Findings from the retrieved public document.
source_sha256: 16e430929281d6a3df3829628dbddb47758361f96fd5f9c6ea5cf422c7c6ec83
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo includes trace and span IDs in JSONL logs so engineers can correlate log entries with distributed traces. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/logging.md)
- In disaggregated serving, the decode worker uses the KV cache produced during prefill to generate output tokens. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/observability-local/logging.md)
