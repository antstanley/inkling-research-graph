---
type: document
title: "SGLang"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview.md
description: Findings from the retrieved public document.
source_sha256: 1f41a21751b71c5ea1145b168d702464fa176880f7a118f16867000fddebcf76
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo integrates SGLang engines into its distributed runtime to support disaggregated serving, KV-aware routing, and request cancellation. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview.md)
- The experimental sidecar runs the Dynamo worker in a separate process from SGLang and connects it to SGLang's Rust server over native gRPC. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview.md)

## Extracted text segment 2

- The SGLang backend documentation covers prefill and decode disaggregation, including key-value cache transfer. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview.md)
- The SGLang observability documentation covers metrics, tracing, and Grafana dashboards. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/sg-lang/overview.md)
