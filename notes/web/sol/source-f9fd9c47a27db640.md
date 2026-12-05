---
type: document
title: "Writing Python Workers in Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/writing-python-workers-in-dynamo.md
description: Findings from the retrieved public document.
source_sha256: d657851965433caac0a193bbc3d18e20ccd224984688d1ff1493891c0e8e15dd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo handles tokenization and preprocessing for workers that expect token IDs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/writing-python-workers-in-dynamo.md)
- When request migration is enabled, the Dynamo frontend can move a partially completed request to another available worker to finish generation. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/writing-python-workers-in-dynamo.md)
