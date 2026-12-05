---
type: document
title: "KVBM Integrations"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/integrations.md
description: Findings from the retrieved public document.
source_sha256: 73fd806be878cfbb9ef06ecea3d01b08b1b24cdb28f9e5c98060079ba6f58189
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- KVBM uses Connector APIs to integrate with vLLM, TRTLLM, and SGLang and influence KV caching, scheduling, and forward pass execution. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/integrations.md)
- The Scheduler coordinates KV block transfers and prepares metadata that the Worker uses to load and offload blocks asynchronously at the end of the forward pass. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/integrations.md)
