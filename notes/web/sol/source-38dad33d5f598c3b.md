---
type: document
title: "Architecture | llm-d"
resource: https://llm-d.ai/docs/architecture
description: Findings from the retrieved public document.
source_sha256: fa274e990659b3ef9ade837162c42453edb38aaf2188b8a4bbfa04f86b3d5685
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The llm-d Endpoint Picker ranks model server pods using live metrics, KV-cache affinity, and configured policies, then selects a pod for the request. [Primary source](https://llm-d.ai/docs/architecture)
- llm-d can run compute-bound prefill and memory-bound decoding on separate specialized workers and transfer KV cache data over RDMA. [Primary source](https://llm-d.ai/docs/architecture)
