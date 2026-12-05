---
type: document
title: "TensorRT-LLM Sidecar"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/sidecar.md
description: Findings from the retrieved public document.
source_sha256: cda8a3a5ffbb1c189f1db7d748e662b02baf9d36178c972f067b632d0b877efa
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The TensorRT-LLM sidecar connects a Dynamo worker to the OpenEngine gRPC server. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/sidecar.md)
- In multi-node data parallel deployments, the leader sidecar registers all ranks and serves inference requests, while worker sidecars relay node-local KV events. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/tensor-rt-llm/sidecar.md)
