---
type: document
title: "Muse-Spark-Open-816B-A42B"
resource: https://docs.nvidia.com/dynamo/dev/recipes/Muse-Spark-Open.md
description: Findings from the retrieved public document.
source_sha256: 9feb4d5d78abc5669409e1bd3fa299645f0ac74577171fedd9dac5aefeae689b
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide recommends SGLang for serving Muse-Spark-Open-816B-A42B on GB200 and GB300 GPUs and documents experimental vLLM and TensorRT-LLM deployments. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/Muse-Spark-Open.md)
- The guide reports that its agentic benchmark trace has about 64,000 input tokens, 400 output tokens, and 90 percent KV cache reuse. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/Muse-Spark-Open.md)

## Extracted text segment 2

- The benchmark job sends five warmup requests one at a time before replaying the trace. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/Muse-Spark-Open.md)
- The source reports that the functional validation runs replayed the first 500 requests in the trace. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/Muse-Spark-Open.md)
