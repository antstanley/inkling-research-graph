---
type: document
title: "DeepSeek-V4-Flash | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-flash
description: Findings from the retrieved public document.
source_sha256: dd1ba07be168bcccde88ca93dda94bf7aef8e2216f34819f16acc4fd90a5bf0d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide covers serving DeepSeek-V4-Flash with Dynamo and vLLM on B200 and H200 GPUs in both aggregated and disaggregated deployments. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-flash)
- The benchmark uses AIPerf to replay the agentic MoonTrace workload against the deployed frontend. The guide specifies 90% KV cache reuse for the trace. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-flash)
