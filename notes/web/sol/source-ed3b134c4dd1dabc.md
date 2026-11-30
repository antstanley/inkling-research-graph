---
type: document
title: "Finding Best Initial Configs using AIConfigurator"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/finding-best-initial-configs.md
description: Findings from the retrieved public document.
source_sha256: 7f2e5af836f492544f427903857cdad6096356558228bee1f2fb01dad7712e38
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- AIConfigurator selects prefill and decode worker counts, parallelism settings, and deployment parameters to maximize Dynamo throughput within service-level targets. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/finding-best-initial-configs.md)
- For QWEN3_32B on 32 GPUs, the documentation's example selects disaggregated serving with an estimated throughput of 812.92 tokens per second per GPU. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/user-guides/finding-best-initial-configs.md)
