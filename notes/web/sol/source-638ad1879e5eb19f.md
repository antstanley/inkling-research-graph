---
type: document
title: "KV Router"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/components/router.md
description: Findings from the retrieved public document.
source_sha256: 42222a83017155c4ef646abd606ee9d96d3f003a853c17b7339618eddcc3cfa3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo KV Router selects a worker by comparing the estimated computational cost of handling the request across workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/router.md)
- In approximation mode, the KV Router uses ApproxKvIndexer to estimate which blocks are cached based on past routing decisions. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/router.md)
