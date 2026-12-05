---
type: document
title: "Dynamo Architecture Flow"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/architecture-flow.md
description: Findings from the retrieved public document.
source_sha256: 70701b249d8983613df1a64294b8c8285e33c4335a78ac1911d34c807d9a501c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses prefill length and queue size to decide whether to run prefill on a separate worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/architecture-flow.md)
- NIXL transfers the prefilled KV cache directly between GPUs into blocks reserved by the Decode Worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/design-docs/architecture-flow.md)
