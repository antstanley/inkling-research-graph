---
type: document
title: "Triton"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/triton/overview.md
description: Findings from the retrieved public document.
source_sha256: e666a0d25f7cb367242c55b3e5842523b10feadf36b41b3f9eaa2985800f2fa6
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Triton Runtime serves tensor models through the Dynamo Frontend using KServe gRPC. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/triton/overview.md)
- Dynamo routes requests by model name and serves the default version even when a request specifies a version. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/triton/overview.md)

## Extracted text segment 2

- The Dynamo Frontend converts embedding requests from JSON into Dynamo tensor requests. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/triton/overview.md)
- Each Dynamo Triton Runtime process serves one task and can serve multiple models for that task. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/triton/overview.md)
