---
type: Research Paper
title: "CacheGen: KV Cache Compression and Streaming for Fast Large Language Model Serving"
description: "Bandwidth-adaptive compressed transfer of precomputed context states."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2310.07240
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2310.07240v6
    title: "Primary paper, arXiv 2310.07240v6"
---

See the [full extracted-text review](../expanded/W4401176373.md) for chunk-level findings and coverage.

# Finding

CacheGen encodes KV tensors so that sending reusable context from storage takes less bandwidth, and adapts compression to the available transfer rate. It reports 3.5–4.3× smaller caches and 3.2–3.7× lower context fetch and processing delay compared with evaluated reusers. Its mechanism improves transport after a reusable cache was identified.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#cachegen) for outgoing citations.

[^paper]: Primary paper and its abstract.
