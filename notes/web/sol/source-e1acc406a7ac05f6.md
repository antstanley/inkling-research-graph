---
type: document
title: "Dynamo Logging"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/observability-local/logging.md
description: Findings from the retrieved public document.
source_sha256: dfc2dcaece2dfa267dc2c20e9785d5777a7b01e7bc2d8a53c9f2db3198dff8bb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo automatically creates spans for requests when JSONL logging is enabled and includes trace and span IDs in its logs. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/observability-local/logging.md)
- Dynamo attaches a custom request ID to every span and log for that request, linking application-level tracking to distributed traces. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/observability-local/logging.md)
