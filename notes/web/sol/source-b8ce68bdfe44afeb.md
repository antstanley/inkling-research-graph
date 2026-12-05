---
type: document
title: "Reference Guide"
resource: https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/reference-guide.md
description: Findings from the retrieved public document.
source_sha256: d01361e35c208ee8f213d91ede752a64f82edf3d6598f9ca89752be98894551b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Precomputed prompt embeddings bypass tokenization in Dynamo’s Rust frontend, and the worker decodes them into tensors. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/reference-guide.md)
- When a user cancels a request, Dynamo automatically cancels it on every worker and frees the associated compute resources. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/backends/v-llm/reference-guide.md)
