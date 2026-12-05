---
type: document
title: "Routing Concepts"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/routing-concepts.md
description: Findings from the retrieved public document.
source_sha256: 0afa5e648c7a6bc173e7d59c826000fc7d69412f26e082c9055e62c3ad8435b2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV cache router scores eligible workers using reusable cache state and projected workload. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/routing-concepts.md)
- Device-aware weighted routing compares CPU and non-CPU groups by capacity-adjusted load, then picks the least-loaded worker in the selected group. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/routing-concepts.md)
