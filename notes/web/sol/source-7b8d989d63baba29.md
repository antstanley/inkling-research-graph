---
type: document
title: "FlexKV Integration in Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/integrations/flex-kv.md
description: Findings from the retrieved public document.
source_sha256: e600a417dd33ac47ad600df8033bdec0a2d27d50e303dbb6e0c458f749f3dcfd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- FlexKV groups tokens into blocks and stores their KV cache across GPU memory, CPU memory, and an SSD or cloud storage tier. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/integrations/flex-kv.md)
- In Dynamo's disaggregated serving setup, the prefill worker offloads its KV cache through FlexKV, and NIXL transfers KV data between the prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/integrations/flex-kv.md)
