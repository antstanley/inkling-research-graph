---
type: document
title: "AIBrix Architecture — AIBrix"
resource: https://aibrix.readthedocs.io/latest/designs/architecture.html
description: Findings from the retrieved public document.
source_sha256: 951ebb465fa48d5b5fbea6fd4fa227a07a3a481ef92a8e676371f038eccc0efa
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Envoy sends inference requests directly to engine pods. [Primary source](https://aibrix.readthedocs.io/latest/designs/architecture.html)
- AIBrix's optional distributed L2 cache lets inference engines reuse KV cache entries from other engines. [Primary source](https://aibrix.readthedocs.io/latest/designs/architecture.html)
