---
type: document
title: "Observability"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/observability.md
description: Findings from the retrieved public document.
source_sha256: 17b5f85210ee98653f7eb2002c1c861288a50ba3ca0545d0f980e270c3656ba5
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo exposes SGLang engine metrics and its own runtime metrics through the same worker endpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/observability.md)
- Forward Pass Metrics send the Planner a batch snapshot after each scheduler iteration, including queue depth and GPU forward pass duration. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/observability.md)

## Extracted text segment 2

- With tracing enabled, Dynamo records one trace per inference request across the frontend, KV router, worker, and SGLang engine. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/observability.md)
- Dynamo defaults to SGLang trace verbosity level 2 to retain per-request spans while reducing scheduler trace volume. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/observability.md)
