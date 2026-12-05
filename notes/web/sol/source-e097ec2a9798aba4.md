---
type: document
title: "DeepSeek-V4-Pro"
resource: https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-pro.md
description: Findings from the retrieved public document.
source_sha256: 844f1aed36911e2f4069b1eb579dfb52a9f5750a4f96346cfc7d17b27642967b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The DeepSeek-V4-Pro recipes use vLLM to serve agentic workloads on B200 and H200 GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-pro.md)
- The documentation reports that disaggregated B200 serving with one prefill worker and one decode worker delivers 6% more tokens per second per GPU than aggregated B200 serving. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/deepseek-v4-pro.md)
