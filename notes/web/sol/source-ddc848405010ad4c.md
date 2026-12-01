---
type: document
title: "Observability"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/observability.md
description: Findings from the retrieved public document.
source_sha256: 8127226737dc65669a4e18885f2801bce813462985bcbc81bded6304f86d536d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo exposes SGLang engine metrics and its own runtime metrics through the same worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/observability.md)
- Dynamo propagates W3C Trace Context through the SGLang request pipeline so traces can be correlated across the frontend, router, and workers. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/observability.md)

## Extracted text segment 2

- With tracing enabled, Dynamo records one end-to-end trace for the full lifecycle of each inference request. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/observability.md)
- Dynamo defaults SGLang tracing to verbosity level 2 to retain per-request detail while suppressing high-volume scheduler spans. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/sg-lang/observability.md)
