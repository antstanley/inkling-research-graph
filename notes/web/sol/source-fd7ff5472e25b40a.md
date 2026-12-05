---
type: document
title: "vLLM Configuration (DynamoVllmConfig)"
resource: https://docs.nvidia.com/dynamo/dev/reference/backends/v-llm-configuration.md
description: Findings from the retrieved public document.
source_sha256: 82bc4795334fe55f58538fcb0a2b33387983c1ef9a3e0a9e74189326b2175ff3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Each Dynamo vLLM configuration field can be set through a command-line flag or an environment variable. The command-line flag takes precedence. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/v-llm-configuration.md)
- With frontend decoding enabled, the Rust frontend decodes multimodal images and sends them to the backend using NIXL RDMA. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/v-llm-configuration.md)

## Extracted text segment 2

- Dynamo accepts multiple conversations in one embedding request and returns one embedding per conversation in input order. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/v-llm-configuration.md)
- Dynamo derives startup benchmark sampling axes from the engine's limits. When an axis exceeds its sample limit, the sweep samples uniformly across the sorted axis and retains both endpoints. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/backends/v-llm-configuration.md)
