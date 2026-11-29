---
type: document
title: "LLM Inference Performance Engineering Best Practices"
resource: https://www.databricks.com/blog/llm-inference-performance-engineering-best-practices
description: Findings from the retrieved public document.
source_sha256: 4870760c4ba3b417b662b91bdd10901e21f701021251c03b7dc2abc953625785
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Key-value caching saves intermediate attention keys and values so later decoding steps can reuse them. [Primary source](https://www.databricks.com/blog/llm-inference-performance-engineering-best-practices)
- MosaicML reports that increasing tensor parallelism from two to four GPUs for MPT-7B reduced per-token latency by about 12% at batch size 1 and 33% at batch size 16. [Primary source](https://www.databricks.com/blog/llm-inference-performance-engineering-best-practices)

## Extracted text segment 2

- The source reports that on one NVIDIA A100, increasing the MPT-7B batch size from 1 to 64 raised throughput 14-fold and request latency fourfold. [Primary source](https://www.databricks.com/blog/llm-inference-performance-engineering-best-practices)
- Grouped Query Attention in Llama 2 reduces KV cache memory by letting multiple query heads share keys and values. [Primary source](https://www.databricks.com/blog/llm-inference-performance-engineering-best-practices)
