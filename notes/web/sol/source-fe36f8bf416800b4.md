---
type: document
title: "KV Events for Custom Engines"
resource: https://docs.nvidia.com/dynamo/v1.1.1/integrations/kv-events-for-custom-engines.md
description: Findings from the retrieved public document.
source_sha256: e5e006501c7bd18fef6986175acad17ef4e53fd7bea720e4af46f90a01c62aca
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV Router uses real-time events from backend workers to track which KV cache blocks each worker holds. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/integrations/kv-events-for-custom-engines.md)
- Dynamo uses cumulative block hashes that cover all tokens from the start of a sequence through the current block, enabling prefix matching across requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/integrations/kv-events-for-custom-engines.md)
