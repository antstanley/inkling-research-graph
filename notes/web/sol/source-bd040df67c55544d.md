---
type: document
title: "v1.0.2"
resource: https://docs.nvidia.com/dynamo/v1.0.2/llms.txt
description: Findings from the retrieved public document.
source_sha256: 95d30cd6023496531504e59fb8e6263f07af78db2dbabbbeea6892735810a712
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- NVIDIA’s documentation reports that Dynamo’s Flash Indexer tracks every cached KV block across all inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/llms.txt)
- Dynamo can run vision encoding on a dedicated worker so it can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/llms.txt)

## Extracted text segment 2

- Dynamo integrates vLLM with CPU and disk storage for KV cache offloading. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/llms.txt)
- Dynamo's KV cache indexer can run as a standalone HTTP service that answers queries about cache block state. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/llms.txt)
