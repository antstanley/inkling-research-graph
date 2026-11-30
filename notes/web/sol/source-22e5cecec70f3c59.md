---
type: document
title: "Router Filtering"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-filtering.md
description: Findings from the retrieved public document.
source_sha256: 6f1bccdb5b8bac7c0e33969eed05eef9c264d9badee5adee31f06f106f706f9a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The KV router checks worker and data-parallel rank eligibility before ranking eligible candidates by KV cache overlap and load. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-filtering.md)
- When queueing is enabled, a request waits if every eligible worker exceeds the configured prefill threshold. The router scores the request once capacity frees up. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/router-filtering.md)
