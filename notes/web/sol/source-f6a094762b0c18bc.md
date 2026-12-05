---
type: document
title: "Fault Tolerance"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance.md
description: Findings from the retrieved public document.
source_sha256: d8344f40c156caa17c01263220fe874316b5540194a32bb750dee68acd7d5a86
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- If a worker fails during LLM inference, Dynamo can transfer the in-flight request to a healthy worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance.md)
- Dynamo rejects new requests when workers are overloaded to prevent failures from spreading. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/fault-tolerance.md)
