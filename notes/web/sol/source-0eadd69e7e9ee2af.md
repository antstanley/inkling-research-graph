---
type: document
title: "KVBM"
resource: https://docs.nvidia.com/dynamo/v1.1.0/components/kvbm.md
description: Findings from the retrieved public document.
source_sha256: cb21889ab471eb4452444ea331ab1d713db35dfde68e277aee57f716f028a269
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KV Block Manager allocates, manages, and shares key-value cache blocks across distributed inference environments. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/kvbm.md)
- The documentation identifies KV cache offloading to CPU memory or storage as most effective when the cache exceeds GPU capacity and reuse saves more time than transfers consume. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/components/kvbm.md)
