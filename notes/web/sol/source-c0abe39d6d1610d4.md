---
type: document
title: "Architecture | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/architecture
description: Findings from the retrieved public document.
source_sha256: cd2ed47829fb695debfa3796ab95d723250de3818b6bb590d1b6bda5fc9779c2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo uses separate communication planes for service discovery, requests, and events. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/architecture)
- The decode worker coordinates with the prefill worker to transfer the KV cache directly between GPUs using NIXL. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/architecture)
