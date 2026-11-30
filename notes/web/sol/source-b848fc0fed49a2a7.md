---
type: document
title: "Router | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/overview
description: Findings from the retrieved public document.
source_sha256: 083e7229fd0eaf840bd7b6cdf0740ef15ed6a81f884460baadc1cb69323c440a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo KV router ranks eligible workers by how much of their KV cache the request can reuse and how much load they are expected to handle. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/overview)
- In disaggregated Dynamo deployments, the router selects one worker for prefill and a separate worker for decoding. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/overview)
