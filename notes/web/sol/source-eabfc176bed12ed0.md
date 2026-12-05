---
type: document
title: "Running KVBM in vLLM"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/kvbm-in-v-llm.md
description: Findings from the retrieved public document.
source_sha256: 2dea1deb718444d1cd7b6158a3b3c3a5e0b9436aa74ab56453ffdf82b0eacdf2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide explains how to use the KV Block Manager to manage and offload vLLM's KV cache. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/kvbm-in-v-llm.md)
- When disk offloading is enabled, KVBM filters CPU-to-disk transfers by default and offloads only KV blocks with a frequency score of at least 2. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/kvbm-in-v-llm.md)
