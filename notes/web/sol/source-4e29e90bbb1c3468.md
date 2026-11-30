---
type: document
title: "Writing Python Workers in Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/writing-python-workers.md
description: Findings from the retrieved public document.
source_sha256: cdc598da26fbbfffe53748678fcec676d6ec7c010805bb803f58e3e02986000a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo tokenizes and preprocesses requests in token-input mode. In text-input mode, the worker's engine handles both tasks. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/writing-python-workers.md)
- When request migration is enabled, Dynamo's frontend can move a partially completed request to another available worker after the original response stream closes early. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/writing-python-workers.md)
