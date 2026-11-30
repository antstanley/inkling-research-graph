---
type: document
title: "DeepSeek-V4-Pro-0813"
resource: https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-pro-0813.md
description: Findings from the retrieved public document.
source_sha256: bdc6d95c0702f661a0c0e3ceac427c30ca6d591eb61fcec2e825e173d9d49a3a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo and vLLM recipe supports both aggregated serving and separate prefill and decode workers for DeepSeek-V4-Pro-0813. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-pro-0813.md)
- The documentation reports that every deployment target serves the full 1,048,576-token context without offloading the KV cache to the CPU. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-pro-0813.md)
