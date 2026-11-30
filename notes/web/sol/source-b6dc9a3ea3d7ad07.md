---
type: document
title: "Qwen3.5-122B-A10B"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-5-122b.md
description: Findings from the retrieved public document.
source_sha256: dfe4fec1a576a507b99f71226552663f55ca8129ea8247a14280c6dafaa8d7dc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Qwen3.5-122B-A10B uses Gated DeltaNet linear attention and applies full attention in every fourth layer. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-5-122b.md)
- The benchmark reports higher output throughput per GPU for aggregated serving on both GPU models under the same SLA. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-5-122b.md)
