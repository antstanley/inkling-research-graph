---
type: document
title: "Fault Tolerance"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance.md
description: Findings from the retrieved public document.
source_sha256: b60b861b2ee43ffa88b615a2ab70587cc5687237bff39c2f36fa63b56d677de7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- If a worker fails while processing a request, Dynamo can transfer the in-progress request to a healthy worker. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance.md)
- Dynamo sheds load by rejecting new requests when workers are overloaded, helping prevent cascading failures. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/fault-tolerance.md)
