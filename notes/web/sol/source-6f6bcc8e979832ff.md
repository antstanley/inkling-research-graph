---
type: document
title: "GEM Training: How Meta Doubled the Efficiency of Its LLM-Scale Ads Foundation Model - Engineering at Meta"
resource: https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/
description: Findings from the retrieved public document.
source_sha256: b296d377c0df281db21d0b4cfa83565436e3d4a05a1f805bf7a5ea311f8d7eed
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Meta reports that GEM’s end-to-end training efficiency doubled to 20–25% model FLOPs utilization while total training FLOPs grew fourfold over 12 months. [Primary source](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)
- GEM’s custom Jagged Flash Attention kernel processes variable-length sequences directly, avoiding the compute overhead of padding them to a uniform length. [Primary source](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)

## Extracted text segment 2

- The source reports that sliding-window attention cut GEM’s long-sequence self-attention latency by up to 68% while keeping normalized entropy unchanged. [Primary source](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)
- GEM uses 2D Fully Sharded Data Parallel with Expert Parallelism for dense parameters and fully sharded 2D model parallelism for sparse parameters. [Primary source](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)

## Extracted text segment 3

- The source reports that NCCLX reduced all-gather usage from 24 streaming multiprocessors to one, improving end-to-end queries per second by about 5% at full training scale. [Primary source](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)
- The source reports that Base Batch Shuffling improved GEM training throughput by 4% and reduced peak memory usage by 4%. [Primary source](https://engineering.fb.com/2026/08/03/ml-applications/training-gem-at-llm-scale-meta-ads-recommendation-foundation-model/)
