---
type: document
title: "Architecture Flow"
resource: https://docs.nvidia.com/dynamo/v1.1.0/design-docs/architecture-flow.md
description: Findings from the retrieved public document.
source_sha256: 2a1ecbf7b7df9a28c41d685c98baa7c670b52ca5f55ec4a80f1bcabf276cbbf8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo’s PrefillRouter selects a prefill worker using either cache overlap and worker load or simple load balancing. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/architecture-flow.md)
- The decode worker coordinates with the prefill worker to transfer the KV cache directly between GPUs via NIXL. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/design-docs/architecture-flow.md)
