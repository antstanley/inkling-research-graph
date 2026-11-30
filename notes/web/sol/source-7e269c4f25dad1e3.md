---
type: document
title: "Finding Best Initial Configs using AIConfigurator"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/finding-best-initial-configs.md
description: Findings from the retrieved public document.
source_sha256: 0fd3da9564b51a9e20e9db1df3f590dbd6f21b2678e2652dfd4dc812b17351ca
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- AIConfigurator selects prefill and decode worker counts, parallelism settings, and other Dynamo deployment parameters to maximize throughput while meeting latency targets. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/finding-best-initial-configs.md)
- For QWEN3_32B on 32 GPUs, the documentation reports that its example selected disaggregated serving at 812.92 tokens per second per GPU. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/user-guides/finding-best-initial-configs.md)
