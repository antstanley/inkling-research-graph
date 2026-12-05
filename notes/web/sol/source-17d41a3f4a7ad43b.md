---
type: document
title: "SGLang Configuration (DynamoSGLangConfig)"
resource: https://docs.nvidia.com/dynamo/dev/reference/backends/sg-lang-configuration.md
description: Findings from the retrieved public document.
source_sha256: cd7f08d265e4281c58823c8a317d2f30f171e2888c061d439316db79f5610ccb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo exposes each SGLang wrapper setting as a CLI flag and an environment variable. The CLI flag takes priority when both are set. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/sg-lang-configuration.md)
- With frontend decoding enabled, Dynamo decodes images and supported videos in its Rust frontend and sends the resulting pixels to the backend over NIXL RDMA. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/sg-lang-configuration.md)
