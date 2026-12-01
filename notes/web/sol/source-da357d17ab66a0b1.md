---
type: document
title: "Fault Tolerance"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance.md
description: Findings from the retrieved public document.
source_sha256: dc68b1a296120926a63b4e3c223b7d54948296b13860941c3b21f4da29e1aba6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo can move an in-flight inference request from a failed worker to a healthy one and resume generation using the tokens already produced. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance.md)
- Dynamo sheds load by rejecting new requests when workers are overloaded, helping prevent cascading failures. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/fault-tolerance.md)
