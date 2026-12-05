---
type: document
title: "FlexKV Integration in Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/integrations/flex-kv.md
description: Findings from the retrieved public document.
source_sha256: 513f19365379098606c3f49c18b52b90ea6b42bbe6832e289d49e802ce40632e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- FlexKV's StorageEngine groups tokens into blocks and stores their key-value cache in the same shape used in GPU memory. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/integrations/flex-kv.md)
- In Dynamo's disaggregated serving setup, the prefill worker uses FlexKV to offload its key-value cache, and NIXL transfers cache data between the prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/integrations/flex-kv.md)
