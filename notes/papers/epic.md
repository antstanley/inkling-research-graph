---
type: Research Paper
title: "EPIC: Efficient Position-Independent Caching for Serving Large Language Models"
description: "Position-independent cache reuse with limited repair at segment starts."
review_scope: Selected source sections and bibliography
resource: https://arxiv.org/abs/2410.15332
tags: [kv-cache, serving]
sources:
  - id: paper
    resource: https://arxiv.org/html/2410.15332v3
    title: "Primary paper, arXiv 2410.15332v3"
---

See the [full extracted-text review](../expanded/W4404088579.md) for chunk-level findings and coverage.

# Finding

EPIC formalizes modular cache reuse for repeated text occurring after varying prefixes. Its LegoLink algorithm repairs boundary effects associated with the first tokens of independently encoded documents. The authors report up to 8× TTFT and 7× throughput improvements in their comparisons. A hosted service exposing exact-prefix cache hits alone does not expose EPIC's model-side mechanism.[^paper]

# Citation trail

See the [academic reference frontier](frontier.md#epic) for outgoing citations.

[^paper]: Primary paper and its abstract.
