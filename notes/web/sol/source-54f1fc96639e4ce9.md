---
type: document
title: "DeepSeek-V4.1-Flash"
resource: https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-1-flash.md
description: Findings from the retrieved public document.
source_sha256: 668d9fc3330939427e8bf0a6120ed9da91c3cc4ebdaf74ec05bc642a6541359a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- All vLLM recipes use DSpark speculative decoding with three draft tokens and verify them as a block. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-1-flash.md)
- At the benchmarked GB200 concurrency, the catalog reports that disaggregated serving raised output throughput per GPU by 21% and increased the 90th-percentile time to first token from 3.52 to 57.12 seconds. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-1-flash.md)

## Extracted text segment 2

- The source reports that both B200 disaggregated workers logged the nvfp4_ds_mla KV cache format with automatic cache dtype selection. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-1-flash.md)
- The SGLang GB200 disaggregated serving configuration uses Mooncake and runs with speculative decoding disabled. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-1-flash.md)
