---
type: document
title: "Introduction to Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.0.2/getting-started/introduction.md
description: Findings from the retrieved public document.
source_sha256: e8fe73e11bc8d8cd8329974927b35f54c14a5192fdec4999a0cf0e56094b552a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo can run prefill and decode on separate devices so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/getting-started/introduction.md)
- Dynamo’s documentation reports that Baseten saw twice-as-fast time to first token and 1.6 times the throughput on Qwen3 Coder 480B A35B with KV cache-aware routing. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/getting-started/introduction.md)

## Extracted text segment 2

- Dynamo can move an in-progress inference request from a failed worker to a healthy one while preserving the partial generation state. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/getting-started/introduction.md)
- Dynamo includes metrics, distributed tracing, and logging to help operators monitor inference deployments. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/getting-started/introduction.md)
