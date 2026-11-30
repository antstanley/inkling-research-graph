---
type: document
title: "Routing Concepts"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/router/routing-concepts.md
description: Findings from the retrieved public document.
source_sha256: 4a91297c7930ba0f52d77872eb86964dc1e55f539952adcfb6f9dc0cb4d3ee69
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV cache router scores workers using a prefill cost that accounts for cached blocks and the worker’s decode load. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/routing-concepts.md)
- Dynamo’s device-aware weighted routing compares CPU and non-CPU groups by load normalized for capacity, then picks the least-loaded worker in the selected group. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/routing-concepts.md)
