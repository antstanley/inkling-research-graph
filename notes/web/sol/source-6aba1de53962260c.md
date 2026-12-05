---
type: document
title: "Fault Tolerance"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance.md
description: Findings from the retrieved public document.
source_sha256: 93309c41bc58b92681d629ca5022ed5fb16e776c7491a60aad3c83d5f0251325
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- If a worker fails during inference, Dynamo can move its in-flight requests to healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance.md)
- Dynamo sheds load by rejecting new requests when workers are overloaded. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/fault-tolerance.md)
