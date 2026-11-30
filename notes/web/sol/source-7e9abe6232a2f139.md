---
type: document
title: "Understanding KVBM components"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/components.md
description: Findings from the retrieved public document.
source_sha256: 16942e01d6da2d0ad04603ead87565ebc42f68366b4c713fa177c310f8114af6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- KVBM manages KV cache blocks across GPU memory, pinned CPU memory, and local NVMe storage. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/components.md)
- KVBM's TransferManager coordinates asynchronous transfers using a separate queue for each transfer path. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/components.md)
