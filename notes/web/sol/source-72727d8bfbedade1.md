---
type: document
title: "Dynamic Request Batching — Ray 3.0.0.dev0"
resource: https://docs.ray.io/en/master/serve/advanced-guides/dyn-req-batch.html
description: Findings from the retrieved public document.
source_sha256: ce82e01ffee307c609ddeb8c700165d98c9b7032b2818708b85a8ecdc179ccd7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Ray Serve queues incoming requests for batch evaluation and returns a separate response to each caller. [Primary source](https://docs.ray.io/en/master/serve/advanced-guides/dyn-req-batch.html)
- Ray Serve supports custom batch sizes based on workload properties such as total graph nodes or total sequence tokens. [Primary source](https://docs.ray.io/en/master/serve/advanced-guides/dyn-req-batch.html)
