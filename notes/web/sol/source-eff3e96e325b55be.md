---
type: document
title: "Architecture Flow"
resource: https://docs.nvidia.com/dynamo/v1.1.1/design-docs/architecture-flow.md
description: Findings from the retrieved public document.
source_sha256: 4cfbfdf7f8fb91e2fead04bf5b8e0af3cf74758cb381d014609106c4850c5cdf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo’s PrefillRouter selects prefill workers using either cache overlap and worker load or simple load balancing. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/architecture-flow.md)
- The decode worker coordinates with the prefill worker to transfer the KV cache directly between GPUs via NIXL. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/architecture-flow.md)
