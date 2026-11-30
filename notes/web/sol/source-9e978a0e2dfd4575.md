---
type: document
title: "Dynamo Architecture Flow"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/architecture-flow.md
description: Findings from the retrieved public document.
source_sha256: 662455d44f9bdafe415f6f9ff32bb659a59354922095f8410bf8f65ab74360a4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo selects a prefill worker using either KV cache overlap and worker load or simple load balancing. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/architecture-flow.md)
- NVIDIA Dynamo uses NIXL to transfer the KV cache directly between the GPUs of the prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/architecture-flow.md)
