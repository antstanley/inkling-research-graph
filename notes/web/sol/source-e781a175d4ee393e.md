---
type: document
title: "Advanced Performance Tuning"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/operations/performance-tuning.md
description: Findings from the retrieved public document.
source_sha256: 07845f2a8648719e07ab2a19153110008741ad9db5ec76508ba2749f3bd2591c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide covers workload-specific performance tuning after initial deployment sizing and topology selection. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/performance-tuning.md)
- The guide explains that smaller KV blocks let the cache reuse prefixes at finer boundaries while increasing bookkeeping and reducing the size of transfer chunks. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/operations/performance-tuning.md)
