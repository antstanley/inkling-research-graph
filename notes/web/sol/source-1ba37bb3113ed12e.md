---
type: document
title: "Fault Tolerance"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance.md
description: Findings from the retrieved public document.
source_sha256: bac059b98f1d1282a7d146ed5d8fd69e59b8fc196d0c7c8147381d61dc41d183
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo can move an in-flight inference request to a healthy worker if the original worker fails. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance.md)
- Dynamo sheds load by rejecting new requests when workers are overloaded to prevent cascading failures. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/fault-tolerance.md)
