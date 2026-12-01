---
type: document
title: "Writing Python Workers in Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/writing-python-workers.md
description: Findings from the retrieved public document.
source_sha256: 4ee0e80146fe66ec02a0754ffca2472a5a66cb36a1e22776bd23b8fd18486ae9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo handles tokenization and preprocessing in token input mode. In raw text mode, the worker's engine handles both. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/writing-python-workers.md)
- When request migration is enabled, Dynamo's frontend can move an incomplete request to another available worker after an EngineShutdown exception closes the response stream. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/writing-python-workers.md)
