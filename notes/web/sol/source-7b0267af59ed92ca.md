---
type: document
title: "vLLM Sidecar"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/sidecar.md
description: Findings from the retrieved public document.
source_sha256: 7529528c9764d381b17e4576f516885e259708e0a4608b3f5d865088e818e523
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The vLLM sidecar connects a Dynamo worker to vLLM through the engine's native gRPC server. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/sidecar.md)
- In the two-node tensor-parallel deployment, the leader node runs the sidecar and the follower node hosts the remaining tensor-parallel ranks. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/sidecar.md)
