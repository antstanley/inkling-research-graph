---
type: document
title: "Reference Guide"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/reference-guide.md
description: Findings from the retrieved public document.
source_sha256: 7050e3e751743b992740815222c11f2d7109c9dbf52aa1ad9a8f59c35d97164e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo passes engine arguments directly to vLLM through vLLM's own argument parser. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/reference-guide.md)
- Dynamo automatically cancels a user-aborted request on every worker, releasing compute resources. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/reference-guide.md)
