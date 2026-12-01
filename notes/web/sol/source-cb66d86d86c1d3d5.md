---
type: document
title: "Writing Python Workers in Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/writing-python-workers.md
description: Findings from the retrieved public document.
source_sha256: 653a21cfbb268619c575c57ec50094ba11a85524fe92015c227bdc3013ba5a05
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo routes requests across worker instances that share the same namespace, component, and endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/writing-python-workers.md)
- When request migration is enabled and another worker is available, the Dynamo frontend can resume generation there after a worker signals an incomplete stream. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/writing-python-workers.md)
