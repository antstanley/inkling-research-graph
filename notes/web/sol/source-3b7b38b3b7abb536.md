---
type: document
title: "Shared Image Cache"
resource: https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/shared-image-cache.md
description: Findings from the retrieved public document.
source_sha256: 9bb9dab69e801ed4f970ff4205ec919f2fff875edad14ecf4b4dbbef145f5730
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s optional shared cache lets worker processes reuse encoded HTTP and HTTPS image bytes before decoding, while each worker keeps its own decoded-image cache. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/shared-image-cache.md)
- Dynamo reads and fills the shared image cache during the request. On a cache miss, the request waits for the Redis write to complete. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/shared-image-cache.md)
