---
type: document
title: "Structural Tag (Guided Decoding for Tool Calls)"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/tool-calling/structural-tag.md
description: Findings from the retrieved public document.
source_sha256: 8ab8efffaf3eb7ee13ec3469b06aff6400c475911db9987495d84e17f1d5dc08
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo uses XGrammar structural tags to limit which tokens the model can generate at each step, enforcing the expected tool-call format. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/tool-calling/structural-tag.md)
- Dynamo checks strict function parameter schemas before inference on its chat completions and responses endpoints and returns HTTP 400 for invalid schemas. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/tool-calling/structural-tag.md)

## Extracted text segment 2

- Dynamo’s schema preflight checks schema structure, object constraints, nesting depth, and size limits. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/tool-calling/structural-tag.md)
- Dynamo supports recursive object schemas through references to locations within the same schema document. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/tool-calling/structural-tag.md)
