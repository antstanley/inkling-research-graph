---
type: document
title: "Running KVBM in vLLM"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/kvbm-in-v-llm.md
description: Findings from the retrieved public document.
source_sha256: dadd0b3cda0ca23134c222d71df9e02ac1e8c8ba5e581e1ccc28b93394be6d86
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide explains how to use the KV Block Manager to manage and offload the KV cache in vLLM. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/kvbm-in-v-llm.md)
- When disk offloading is enabled, KVBM filters CPU-to-disk transfers by default and offloads only blocks with a frequency score of at least two. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/kvbm-in-v-llm.md)
