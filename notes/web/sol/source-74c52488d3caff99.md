---
type: document
title: "Conditional Disaggregation"
resource: https://docs.nvidia.com/dynamo/dev/advanced-customizations/conditional-disaggregation.md
description: Findings from the retrieved public document.
source_sha256: e12a9c7b823fa9a055ecdbc85d7bd67c054ffffed07293d6ee803ede34a17425
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's conditional disaggregation routes each request either through separate prefill and decode workers or to a single decode worker that performs both stages. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/conditional-disaggregation.md)
- The router uses KV cache events from decode workers to estimate how many prompt tokens still need processing and decide whether to perform prefill on the decode worker. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/conditional-disaggregation.md)
