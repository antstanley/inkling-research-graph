---
type: document
title: "Writing Python Workers in Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/writing-python-workers.md
description: Findings from the retrieved public document.
source_sha256: 21789ede97f53e56a6d009029b59a8b26c5811fd9e7ec5afba73a4ccafcdb1a1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo tokenizes inputs for Python workers configured to receive token IDs. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/writing-python-workers.md)
- With request migration enabled, Dynamo's frontend can resume generation on another available worker when the original worker signals an incomplete response during shutdown. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/writing-python-workers.md)
