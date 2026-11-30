---
type: document
title: "Dynamo Architecture Flow"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/design-docs/architecture-flow.md
description: Findings from the retrieved public document.
source_sha256: 1eb6cbc2314e85d560c05a7ca95a78242e5ef6ac5c7230b769034d7d5431716c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The NVIDIA Dynamo frontend serves HTTP requests and handles tokenization, chat templating, and routing within the same component. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/design-docs/architecture-flow.md)
- When prefill runs remotely, NIXL transfers the resulting KV cache directly into GPU memory blocks reserved by the Decode Worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/design-docs/architecture-flow.md)
