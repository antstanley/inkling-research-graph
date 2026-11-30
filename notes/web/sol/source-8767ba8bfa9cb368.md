---
type: document
title: "KV-Aware Routing on Kubernetes"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/overview.md
description: Findings from the retrieved public document.
source_sha256: cae55c7edb9892e3029bf414a4534df506beb3343cb31793a8b8d2274a12bfad
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo offers two KV-aware routing topologies on Kubernetes. The Dynamo Frontend selects the worker in one, and the Endpoint Picker Plugin selects it in the Gateway API topology. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/overview.md)
- Both topologies can use KV cache events published by workers to account for prefix overlap and active load. They can use predicted state when precise events are unavailable. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-aware-routing/overview.md)
