---
type: document
title: "Admission Control Architecture"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/fault-tolerance/admission-control-architecture.md
description: Findings from the retrieved public document.
source_sha256: ec79a2f47f859c740f9d0f3fed5f8208778949f0ed0f6a4af8884118add2ad05
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo gives each backend worker an admission gate that keeps excess requests outside the engine using two limits and a bounded FIFO queue. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/fault-tolerance/admission-control-architecture.md)
- NVIDIA Dynamo plans router policies for admission based on service-level objectives, request prioritization, and fair capacity sharing across request classes. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/fault-tolerance/admission-control-architecture.md)
